#!/usr/bin/env python3
"""Offline replay by default. --recompile also runs all 400 Lean processes."""

import argparse
import csv
import io
import json
import math
import statistics
import tempfile
from collections import Counter
from pathlib import Path

from build import ROOT, build, write
from compile_lean import audit, recompile
from exact import D_NAMES, SAMPLES, SEED, evaluate
from figure import plot
from policy import SELECTORS, WHEEL_SHA, decisions


def dump(data):
    return json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True) + "\n"


def lines(data):
    return "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in data)


def table(rows):
    text = io.StringIO()
    writer = csv.DictWriter(text, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return text.getvalue()


def flatten(row):
    record = {k: v for k, v in row.items() if k != "metrics"}
    for k, m in row["metrics"].items():
        record[k + "_exact"] = m["exact"]
        record[k] = m["rate"]
        record[k + "_lo95"], record[k + "_hi95"] = m["ci95"] or (None, None)
    return record


def timings(data):
    def dist(field):
        ms = sorted(v[field] / 1e6 for v in data)
        return {
            "mean": statistics.mean(ms),
            "median": statistics.median(ms),
            "p95": ms[math.ceil(0.95 * len(ms)) - 1],
            "n": len(ms),
        }

    return {k[:-3] + "_ms": dist(k) for k in ("lean_ns", "gate_ns", "gate_and_scan_ns")}


def diagnoses(specs, rows):
    candidates = [c for s in specs for c in s["pool"]]
    joined = list(zip(candidates, rows, strict=True))
    out = []
    for category in ("A", "B", "C", "D", "E", *D_NAMES):
        group = [r for c, r in joined if category in (c["category"], c["variant"])]
        out.append(
            dict(
                group=category,
                n=len(group),
                signature_only_hard=sum(d["signature_only"]["hard_reject"] for d in group),
                compared_hard=sum(d["compared"]["hard_reject"] for d in group),
                any_advisory=sum(
                    any(not f["hard"] for f in d["compared"]["findings"]) for d in group
                ),
                definition_advisory=sum("compared_definition" in d["escalations"] for d in group),
                any_new_S012=sum(bool(d["novel"]) for d in group),
                **{k + "_rejected": sum(not d["passes"][k] for d in group) for k in SELECTORS},
            )
        )
    return out


def compute(specs, rows, times, exhaust):
    summary, contrasts, by_task = evaluate(specs, rows, exhaust)
    diagnosis = diagnoses(specs, rows)
    meta = {
        "tasks": 20,
        "candidates": 320,
        "compiled": sum(d["passes"]["compile"] for d in rows),
        "categories": Counter(c["category"] for s in specs for c in s["pool"]),
        "bootstrap": {
            "unit": "task",
            "samples": SAMPLES,
            "seed": SEED,
            "method": "paired nearest-rank percentile",
        },
        "wheel_sha256": WHEEL_SHA,
        "engine": "SpecCone 1.1.0",
        "units": "probability",
        "latency": timings(times),
        "unique_subsets": 20 * sum(math.comb(16, n) for n in (1, 4, 16)),
    }
    # Transparent checks against simple ablations. No label or file ID enters either policy.
    controls = {}
    for s in specs:
        for c in s["pool"]:
            ref = (ROOT / s["reference"]).read_text().split("\n\n")[1]
            controls[c["id"]] = (ROOT / c["source"]).read_text().split("\n\n")[1] == ref
    meta["controls"] = {
        "raw_gate_vs_lock_disagreements_among_successful_compilations": sum(
            d["passes"]["compile"]
            and (not d["compared"]["hard_reject"]) != d["passes"]["speclock"]
            for d in rows
        ),
        "local_vs_simple_post_freeze_disagreements": sum(
            d["passes"]["speccone_local"] != (d["passes"]["speclock"] and controls[d["id"]])
            for d in rows
        ),
        "survivors_after_also_freezing_import": sum(
            d["passes"]["speccone_local"] and d["dependency_matches"] for d in rows
        ),
    }
    return {
        "results/curve.svg": plot(summary),
        "results/summary.json": dump(
            {
                "metadata": meta,
                "summary": summary,
                "paired_vs_lock": contrasts,
                "diagnostics": diagnosis,
            }
        ),
        "results/summary.csv": table(list(map(flatten, summary))),
        "results/paired_vs_lock.csv": table(list(map(flatten, contrasts))),
        "results/per_task.csv": table(by_task),
        "results/diagnostics.csv": table(diagnosis),
        "receipts/decisions.jsonl": lines(rows),
        "receipts/timings.jsonl": lines(times),
    }, summary


def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--exhaustive", action="store_true", help="cross-check the formula by subset enumeration"
    )
    action = parser.add_mutually_exclusive_group()
    action.add_argument(
        "--record",
        action="store_true",
        help="maintainers only: refresh derived files and local gate timings",
    )
    action.add_argument(
        "--recompile",
        action="store_true",
        help="fresh Lean run, leaving published receipts untouched",
    )
    parser.add_argument("--jobs", type=int, default=1, help="parallel tasks for --recompile")
    args = parser.parse_args()
    specs = build()
    data = audit(specs, ROOT / "receipts")
    if args.recompile:
        with tempfile.TemporaryDirectory(dir=ROOT) as t:
            recompile(Path(t), args.jobs)
            replay = audit(specs, Path(t))
            for src, stored in data.items():
                for k in ("exit", "sha256", "dependency_sha256", "axioms", "printed_type"):
                    assert replay[src][k] == stored[k], (src, k)
            print("Fresh compile matches all 400 sources, exits, axiom sets and printed types.")
    rows, new_times = decisions(specs, data)
    times = (
        new_times
        if args.record
        else [
            json.loads(line)
            for line in (ROOT / "receipts/timings.jsonl").read_bytes().splitlines()
        ]
    )
    for old, new in zip(times, new_times, strict=True):
        assert old["id"] == new["id"] and old["lean_ns"] == new["lean_ns"]
        assert 0 < old["gate_ns"] <= old["gate_and_scan_ns"]
    files, summary = compute(specs, rows, times, args.exhaustive)
    for name, content in files.items():
        if args.record:
            write(ROOT / name, content)
        elif (ROOT / name).read_bytes() != content.encode():
            raise ValueError("replay mismatch: " + name)
    exits = sum(d["passes"]["compile"] for d in rows)
    subsets = len(specs) * sum(math.comb(len(specs[0]["pool"]), n) for n in (1, 4, 16))
    print(
        f"{len(specs)} tasks | {len(rows)} attempts | {exits} exit 0 | {len(rows) - exits} negative controls | {subsets:,} distinct subsets"
    )
    print("regime     N selector             valid    hacks  abstain")
    for row in summary:
        values = " ".join(
            f"{100 * row['metrics'][k]['rate']:7.2f}%" for k in ("A", "hack", "abstain")
        )
        print(f"{row['regime']:<9} {row['n']:2} {row['selector']:<19} {values}")
    print("Stored elapsed times (ms)", json.dumps(timings(times), sort_keys=True))
    if args.exhaustive:
        print("Exact enumeration agrees, including every tie and abstention.")


if __name__ == "__main__":
    run()
