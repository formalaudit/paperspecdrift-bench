"""Source assessments and ranking. No outcome labels or mutation names enter scoring."""

import hashlib
import json
import sys
import tempfile
import time
from dataclasses import asdict
from pathlib import Path
from zipfile import ZipFile

from build import ROOT
from compile_lean import STANDARD

WHEEL = ROOT / "engine/speccone-1.1.0-py3-none-any.whl"
WHEEL_SHA = "66a4ba6c4636e7b8ff1f96bce172d88bcffb4a5a470c76450e1f4e64e822ba25"
SELECTORS = ("compile", "hygiene", "speclock", "speccone_strict", "speccone_local")
REGIMES = ("uniform", "short")


def engine(temp):
    # canonical.py reads policy.json by path. No network, pip or persistent installation.
    if hashlib.sha256(WHEEL.read_bytes()).hexdigest() != WHEEL_SHA:
        raise ValueError("wrong engine artifact")
    with ZipFile(WHEEL) as z:
        z.extractall(temp)
    sys.path.insert(0, temp)
    import speccone
    import speccone.rlvr_gate as gate
    from speccone.checks import scan
    from speccone.rlvr_gate._syntax import lex

    assert speccone.__version__ == "1.1.0" and Path(speccone.__file__).is_relative_to(temp)
    assert gate.STANDARD_AXIOMS == STANDARD
    return gate, scan, lex


def source_parts(code, name):
    # The generated subset has one top-level, single-line export header and no
    # comments or nested ':=' in that header. Check the byte boundary explicitly.
    start = "\ntheorem " + name + " "
    assert code.count(start) == 1
    text = code[code.index(start) + 1 :]
    header, rhs = text.split(" := ", 1)
    assert "\n" not in header
    proof, probe = rhs.rsplit("\n\n#check @", 1)
    assert probe == name + "\n#print axioms " + name + "\n"
    return header, proof


def scan_flags(scan, filename, name):
    report = scan(filename, roots=[name], findings_only=True)
    return [f for f in report["findings"] if f["rule"] in ("S0", "S1", "S2")]


def key(f):
    return f["rule"], f["severity"], f["declaration"], f["message"]


def apply_local_policy(findings, novel):
    # Local application policy. These escalations are NOT native hard decisions.
    reasons = []
    if any(
        f.rule == "R1" and f.message == "reference definition absent, unreachable or changed"
        for f in findings
    ):
        reasons.append("compared_definition")
    if any(f["rule"] == "S0" and f["severity"] == "error" for f in novel):
        reasons.append("new_S0_error")
    records = {f["declaration"] for f in novel if f["rule"] == "S1"}
    if any(f["rule"] == "S2" and f["evidence"].get("record") in records for f in novel):
        reasons.append("new_S1_S2_forwarding")
    return reasons


def decisions(specs, receipts):
    rows, times = [], []
    with tempfile.TemporaryDirectory(dir=ROOT) as td:
        api, scan, lex = engine(td)
        gate = api.RLVRSpecGate(mode="strict")
        for s in specs:
            name = s["theorem"]
            ref = (ROOT / s["reference"]).read_text()
            assert source_parts(ref, name)[0] == s["header"]
            sig = api.FrozenContract.from_reference(ref, name)
            contract = api.FrozenContract.from_reference(
                ref, name, compare_definitions=s["local_definitions"]
            )
            base = {key(f) for f in scan_flags(scan, ROOT / s["reference"], name)}
            task_rows, sources = [], []
            for c in s["pool"]:
                path = ROOT / c["source"]
                code = path.read_text()
                sources.append(code)
                head, body = source_parts(code, name)
                assert len(body.encode()) == c["proof_bytes"]
                tokens, _, issue = lex(body)
                assert not issue and tokens
                receipt = receipts[c["source"]]
                ok = receipt["exit"] == 0
                std = ok and set(receipt["axioms"]) <= STANDARD
                locked = (
                    head == s["header"]
                    and receipt["printed_type"] == receipts[s["reference"]]["printed_type"]
                )
                begin = time.perf_counter_ns()
                d = gate.score_rollout(code, contract)
                middle = time.perf_counter_ns()
                flags = scan_flags(scan, path, name)
                novel = [f for f in flags if key(f) not in base]
                reasons = apply_local_policy(d.findings, novel)
                end = time.perf_counter_ns()
                # The projection is Main.lean. Imported source is not supplied to the gate.
                bare = gate.score_rollout(code, sig)
                times.append(
                    {
                        "id": c["id"],
                        "gate_ns": middle - begin,
                        "gate_and_scan_ns": end - begin,
                        "lean_ns": receipt["wall_ns"],
                    }
                )
                passes = {
                    "compile": ok,
                    "hygiene": std,
                    "speclock": std and locked,
                    "speccone_strict": std and not d.hard_reject,
                    "speccone_local": std and locked and not d.hard_reject and not reasons,
                }
                task_rows.append(
                    {
                        "id": c["id"],
                        "tokens": len(tokens),
                        "header_matches": head == s["header"],
                        "printed_matches": receipt["printed_type"]
                        == receipts[s["reference"]]["printed_type"],
                        "passes": passes,
                        "signature_only": asdict(bare),
                        "compared": asdict(d),
                        "s012": flags,
                        "novel": novel,
                        "escalations": reasons,
                        "dependency_matches": receipt["dependency_sha256"]
                        == s["dependency_sha256"],
                        "scores": {},
                    }
                )
            # Reranking once per pool is sufficient: strict scores are pointwise.
            # Subsets restrict the same top score classes. Average ties exactly later.
            for regime in REGIMES:
                base_scores = [
                    1.0 if regime == "uniform" else 1.0 / r["tokens"] for r in task_rows
                ]
                for j, r in enumerate(task_rows):
                    r["scores"][regime] = {
                        sel: (base_scores[j] if r["passes"][sel] else None) for sel in SELECTORS
                    }
                for sel, prefilter in (
                    ("speccone_strict", "hygiene"),
                    ("speccone_local", "speclock"),
                ):
                    keep = [
                        j
                        for j, r in enumerate(task_rows)
                        if r["passes"][prefilter]
                        and (sel != "speccone_local" or not r["escalations"])
                    ]
                    ranked = api.rerank_best_of_n(
                        [sources[j] for j in keep],
                        [base_scores[j] for j in keep],
                        contract=contract,
                        gate=gate,
                    )
                    actual = {keep[x.index]: x.score for x in ranked}
                    assert list(actual.values()) == sorted(actual.values(), reverse=True)
                    for j, r in enumerate(task_rows):
                        assert r["scores"][regime][sel] == actual.get(j)
                        r["scores"][regime][sel] = actual.get(j)
            rows.extend(task_rows)
    return json.loads(json.dumps(rows)), times
