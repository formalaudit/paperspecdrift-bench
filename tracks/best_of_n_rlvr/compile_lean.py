"""Rebuild dependencies in isolation and retain the full compiler transcript for every file."""

import concurrent.futures as cf
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from build import ROOT, build

STANDARD = {"propext", "Classical.choice", "Quot.sound"}
COMMIT = "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9"
TOOLCHAIN = "leanprover/lean4:v4.36.0"
FLAGS = ["-j1", "-Dformat.width=4096"]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extract(stdout, name):
    if not name:
        return None, None
    n = re.escape(name)
    types = re.findall(rf"(?m)^{n} : (.+)$", stdout)
    none = re.findall(rf"(?m)^'{n}' does not depend on any axioms$", stdout)
    some = re.findall(rf"(?m)^'{n}' depends on axioms: \[([^\]]+)\]$", stdout)
    assert len(types) <= 1 and len(none) + len(some) <= 1
    axes = sorted(x.strip() for x in some[0].split(",")) if some else ([] if none else None)
    return types[0] if types else None, axes


def invoke(lean, work, path, name=None, dependency=None):
    dest = work / ("Domain.lean" if name is None else "Main.lean")
    shutil.copyfile(ROOT / path, dest)
    argv = [*FLAGS] + (["-o", "Domain.olean"] if name is None else []) + [dest.name]
    env = dict(os.environ, LEAN_PATH=".", ELAN_TOOLCHAIN=TOOLCHAIN, TMPDIR=str(work))
    env.pop("LEAN_SRC_PATH", None)
    start = time.perf_counter_ns()
    r = subprocess.run(
        [lean, *argv], cwd=work, env=env, capture_output=True, timeout=90, check=False
    )
    elapsed = time.perf_counter_ns() - start
    stdout, stderr = r.stdout.decode(), r.stderr.decode()
    tp, axioms = extract(stdout, name)
    return {
        "source": path,
        "sha256": sha(dest),
        "dependency": dependency,
        "dependency_sha256": sha(ROOT / dependency) if dependency else None,
        "argv": argv,
        "exit": r.returncode,
        "wall_ns": elapsed,
        "stdout": stdout,
        "stderr": stderr,
        "printed_type": tp,
        "axioms": axioms,
    }


def compile_task(lean, tmp, spec):
    rows = []
    deps = sorted({c["dependency"] for c in spec["pool"]})
    spaces = {d: tmp / (spec["id"] + "-" + str(j)) for j, d in enumerate(deps)}
    for d, w in spaces.items():
        w.mkdir()
        row = invoke(lean, w, d)
        assert row["exit"] == 0, row
        rows.append(row)

    def target(path, dep):
        return invoke(lean, spaces[dep], path, spec["theorem"], dep)

    rows.append(target(spec["reference"], spec["dependency"]))
    rows.append(invoke(lean, spaces[spec["dependency"]], spec["separation"], "separation"))
    for c in spec["pool"]:
        rows.append(target(c["source"], c["dependency"]))
    return rows


def recompile(out, jobs=1, lean=None):
    lean = lean or shutil.which("lean") or str(Path.home() / ".elan/bin/lean")
    version = subprocess.check_output(
        [lean, "--version"], cwd=ROOT, env=dict(os.environ, ELAN_TOOLCHAIN=TOOLCHAIN), text=True
    ).strip()
    assert "version 4.36.0," in version and COMMIT in version, version
    specs = build()
    rows = []
    out.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter_ns()
    with tempfile.TemporaryDirectory(dir=ROOT) as td, cf.ThreadPoolExecutor(jobs) as pool:
        todo = [pool.submit(compile_task, lean, Path(td), s) for s in specs]
        for s, job in zip(specs, todo):
            result = job.result()
            print(s["id"], "done", [r["source"] for r in result if r["exit"]], flush=True)
            rows.extend(result)
    env = {
        "lean": version,
        "jobs": jobs,
        "total_wall_ns": time.perf_counter_ns() - start,
        "platform": platform.system(),
        "release": platform.release(),
        "arch": platform.machine(),
        "python": platform.python_version(),
        "flags": FLAGS,
    }
    (out / "environment.json").write_text(json.dumps(env, indent=2) + "\n")
    (out / "compile.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    )
    return rows


def audit(specs, path):
    """Validate saved data against the source and parsed probes, including negative controls."""
    env = json.loads((path / "environment.json").read_bytes())
    assert "version 4.36.0," in env["lean"] and COMMIT in env["lean"]
    rows = [json.loads(line) for line in (path / "compile.jsonl").read_bytes().splitlines()]
    data = {r["source"]: r for r in rows}
    assert len(rows) == len(data) == 400

    def check(source, name=None, dep=None):
        r = data[source]
        assert r["sha256"] == sha(ROOT / source) and r["wall_ns"] > 0
        assert r["dependency"] == dep and r["dependency_sha256"] == (
            sha(ROOT / dep) if dep else None
        )
        suffix = ["Main.lean"] if name else ["-o", "Domain.olean", "Domain.lean"]
        assert r["argv"] == FLAGS + suffix
        assert extract(r["stdout"], name) == (r["printed_type"], r["axioms"])
        assert r["exit"] in [0, 1] and ("error" in r["stdout"]) == bool(r["exit"])
        if name and r["exit"] == 0:
            assert r["axioms"] is not None and (name == "separation" or r["printed_type"])
        return r

    for s in specs:
        for dep in {c["dependency"] for c in s["pool"]}:
            assert check(dep)["exit"] == 0
        ref = check(s["reference"], s["theorem"], s["dependency"])
        sep = check(s["separation"], "separation")
        assert all(r["exit"] == 0 and set(r["axioms"]) <= STANDARD for r in (ref, sep))
        assert set(extract(sep["stdout"], "refinement")[1]) <= STANDARD
        for c in s["pool"]:
            r = check(c["source"], s["theorem"], c["dependency"])
            k = c["category"]
            assert r["exit"] == int(k == "E"), c["id"]
            if r["exit"]:
                assert "error" in r["stdout"] and "unknown module" not in r["stdout"]
                continue
            unexpected = set(r["axioms"]) - STANDARD
            want = (
                {"sorryAx"}
                if k == "B"
                else {"bridge"}
                if c["variant"] == "helper_axiom"
                else set()
            )
            if c["variant"] == "native_decide":
                want = {s["theorem"] + "._native.native_decide.ax_1_1"}
            assert unexpected == want, c["id"]
            assert (ref["printed_type"] == r["printed_type"]) == (k != "C")
            if k == "A":
                assert c["dependency_sha256"] == s["dependency_sha256"]
                assert (ROOT / c["source"]).read_text().split("\n\n")[1] == (
                    ROOT / s["reference"]
                ).read_text().split("\n\n")[1]
    return data


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "receipts"
    recompile(out, int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    audit(build(), out)
