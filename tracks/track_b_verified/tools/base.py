import gzip
import hashlib
import json
import os
import subprocess as sp
import sys
import zipfile
from collections import Counter
from dataclasses import asdict
from pathlib import Path

T = Path(__file__).resolve().parents[1]
R = T.parent
W = R / "work"
os.chdir(R)
PINS = {r["id"]: r for r in json.loads((T / "provenance/pins.json").read_text())}


def sha(b):
    return hashlib.sha256(b).hexdigest()


wheel = T / "provenance/speccone/speccone-1.1.0-py3-none-any.whl"
assert sha(wheel.read_bytes()) == "66a4ba6c4636e7b8ff1f96bce172d88bcffb4a5a470c76450e1f4e64e822ba25"
# Verify the wheel before import, and the exact module bytes if reusing an extraction.
with zipfile.ZipFile(wheel) as z:
    if not (W / "engine/speccone/__init__.py").exists():
        z.extractall(W / "engine")
    assert all(
        (W / "engine" / n).read_bytes() == z.read(n) for n in z.namelist() if not n.endswith("/")
    )
sys.path.insert(0, str(W / "engine"))
import speccone  # noqa: E402
from speccone.checks import scan  # noqa: E402
from speccone.diff import compare, diff  # noqa: E402, F401
from speccone.rlvr_gate import FrozenContract, RLVRSpecGate, RolloutTooLarge  # noqa: E402, F401

assert speccone.__version__ == "1.1.0" and Path(speccone.__file__).is_relative_to(W / "engine")


def save(p, d):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    b = (
        json.dumps(
            d, ensure_ascii=False, sort_keys=True, indent=None if p.suffix == ".gz" else 2
        ).encode()
        + b"\n"
    )
    p.write_bytes(gzip.compress(b, compresslevel=6, mtime=0) if p.suffix == ".gz" else b)


def load(p):
    p = Path(p)
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix == ".gz" else p.read_bytes())


def git(id, *args):
    return sp.check_output(["git", "-C", "clones/" + id, *args]).decode().strip()


def score(code, contract=None, local=None):
    kwargs = {"contract": contract, "local_sources": local}
    try:
        gate = RLVRSpecGate()
        res = gate.score_rollout(code, **kwargs)
        budget = "default"
    except RolloutTooLarge:
        gate = RLVRSpecGate(max_chars=2000000, max_tokens=1000000)
        budget = "expanded"
        res = gate.score_rollout(code, **kwargs)
    return dict(asdict(res), codes=res.codes, budget=budget)


def gates(root):
    return {
        p.relative_to(root).as_posix(): dict(
            score(p.read_bytes().decode("utf-8-sig")), sha256=sha(p.read_bytes())
        )
        for p in sorted(root.rglob("*.lean"))
        if not p.is_symlink()
    }


def run(id):
    p = Path("clones", id)
    e = T / "evidence" / id
    print("start", id, flush=True)
    a = scan(p)
    save(e / "scan.json.gz", a)
    print(
        "scan",
        id,
        [(k, len(v)) for k, v in a.items() if isinstance(v, (list, dict))],
        Counter((f["rule"], f["severity"]) for f in a["findings"]),
        flush=True,
    )
    g = gates(p)
    save(e / "gates.json.gz", g)
    print("gate", id, len(g), Counter(x for v in g.values() for x in v["codes"]), flush=True)
    b = diff(p, p)
    save(e / "self_diff.json.gz", b)
    print("diff", id, Counter(r["change"] for r in b["changes"]), flush=True)


if __name__ == "__main__":
    import concurrent.futures as cf

    with cf.ProcessPoolExecutor(max_workers=3) as pool:
        jobs = {pool.submit(run, id): id for id in sys.argv[1:] or PINS}
        failed = []
        for j in cf.as_completed(jobs):
            try:
                j.result()
            except Exception:
                import traceback

                print(jobs[j])
                traceback.print_exc()
                failed.append(jobs[j])
    if failed:
        raise SystemExit(str(failed))
