"""Portable checks for the sealed archive. This module never contacts Git or Lake."""

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
T = ROOT / "tracks/track_b_verified"
SEAL = "ac4250f579db488c97cdc01a088b701a27ce645116336a319322b715a9999a93"
STANDARD = {"propext", "Classical.choice", "Quot.sound"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check_seal():
    raw = (T / "SHA256SUMS").read_bytes()
    assert sha(raw) == SEAL
    paths = [
        p
        for p in T.rglob("*")
        if p.is_file()
        and p.name not in ("SHA256SUMS", ".DS_Store")
        and "__pycache__" not in p.parts
    ]
    assert len(paths) == 994 and not any(p.is_symlink() for p in T.rglob("*"))
    assert raw.decode() == "".join(
        f"{sha(p.read_bytes())}  {p.relative_to(T)}\n" for p in sorted(paths)
    )


@contextmanager
def archive():
    """Run the sealed pairing program in an ephemeral tree. Its wheel loader changes cwd."""
    check_seal()
    old = Path.cwd()
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        scratch = Path(tmp) / "archive"
        for folder in ("tools", "B2", "provenance/speccone"):
            shutil.copytree(T / folder, scratch / folder)
        shutil.copyfile(T / "provenance/pins.json", scratch / "provenance/pins.json")
        try:
            inputs = subprocess.check_output(
                [sys.executable, "-B", str(scratch / "tools/paired.py"), "--inputs"], cwd=tmp
            )
            sys.path.insert(0, str(scratch / "tools"))
            import assemble
            import base
            import evaluate
            from speccone.parser import parse_source

            os.chdir(old)
            manifest = [
                json.loads(l)
                for l in (T / "TRACK_B_VERIFIED_MANIFEST.jsonl").read_bytes().splitlines()
            ]
            assert Counter(r["track"] for r in manifest) == {"census": 10, "B1": 11, "B2": 10}
            assert len({r["case"] for r in manifest}) == 31
            for r in manifest:
                pin = base.PINS[r["pin"]]
                assert r["commit"] and re.fullmatch("[0-9a-f]{40}", r["commit"])
                assert r["license"] == "Apache-2.0" and r["license_url"].endswith(
                    "/" + r["commit"] + "/LICENSE"
                )
                assert r["speccone"] == "1.1.0" and r["repo_url"] == pin["repo_url"]
                assert r["split_pin_sha"] == pin["commit"]
            env = base.load(T / "provenance/environment.json")
            assert env["split_b"]["source_sha256"] == sha(
                (ROOT / "split_b" / env["split_b"]["input"]).read_bytes()
            )
            for c in env["components"]:
                if "license_copy" in c:
                    assert sha((T / c["license_copy"]).read_bytes()) == c["license_sha256"]
            yield SimpleNamespace(
                b=base,
                a=assemble,
                e=evaluate,
                parser=parse_source,
                data=manifest,
                paired=[json.loads(l) for l in inputs.splitlines()],
                summary=base.load(T / "SUMMARY.json"),
            )
        finally:
            os.chdir(old)


def census(ctx):
    load = ctx.b.load
    s = ctx.summary
    pins = [r for r in ctx.data if r["track"] == "census"]
    assert len({r["owner"].lower() for r in pins}) == 10
    rows, signals, roles, same = [], Counter(), Counter(), Counter()
    for r in pins:
        z = T / r["evidence"]
        assert r["split_pin_sha"] == r["commit"]
        assert "LICENSE" in r["notices"]
        for n, notice in r["notices"].items():
            assert (T / notice["copy"]).name == n and sha(
                (T / notice["copy"]).read_bytes()
            ) == notice["sha256"]
        g = load(z / "gates.json.gz")
        inv = load(z / "inventory.json.gz")
        assert set(g) == set(inv) and len(g) == r["metrics"]["files"]
        for name, rec in inv.items():
            assert (
                g[name]["sha256"] == rec["sha256"] and g[name]["hard_reject"] == rec["hard_gate"]
            )
            assert (
                sum(a[2] == "placeholder" for a in rec["token_audit"])
                == rec["direct_placeholders"]
            )
            if rec["direct_placeholders"]:
                assert rec["role"] in ("challenge", "challenge_package")
            roles[rec["role"]] += 1
            rows.append(rec)
        for mode, review in [
            ("scan", "reviews"),
            ("library-scan", "library-reviews"),
            ("natural-target", "natural-reviews"),
        ]:
            sc = load(z / (mode + ".json.gz"))
            rev = load(z / (review + ".json"))
            assert sum(f["rule"] in ("S0", "S1", "S2") for f in sc["findings"]) == len(rev)
            assert all(v["decision"] and 1 <= v["line"] <= inv[v["path"]]["lines"] for v in rev)
            if mode == "scan":
                signals.update(v["rule"] + "." + v["severity"] for v in rev)
        for change in load(z / "self_diff.json.gz")["changes"]:
            assert not any(v for k, v in change.items() if k.endswith("_changed"))
            same[change["change"]] += 1
    assert len(rows) == 1041 and sum(r["lines"] for r in rows) == 274574
    assert s["raw_review"] == signals and s["roles"] == roles and s["self_diff"] == same
    assert roles["library"] == 1010 and s["all_paths"] == ctx.a.confusion(rows)
    assert s["library"] == ctx.a.confusion([r for r in rows if r["role"] == "library"], True)
    assert s["unique_blobs"] == ctx.a.confusion(list({r["sha256"]: r for r in rows}.values()))
    print(
        "PASS 10 pins, 1,041 inventory entries, 1,010 library paths, confusion tables and self-diffs"
    )


def history(ctx):
    load = ctx.b.load
    pairs = [r for r in ctx.data if r["track"] == "B1"]
    count, replayed, segments = 0, [], 0
    assert len({r[side]["commit"] for r in pairs for side in ("parent", "child")}) == 22
    assert Counter(r["pin"] for r in pairs) == ctx.summary["B1"]["by_pin"]
    for r in pairs:
        z = T / r["evidence"]
        assert r["commit"] == r["child"]["commit"]
        for side in ("parent", "child"):
            d = r[side]
            raw = (T / d["included_source"]).read_bytes()
            assert sha(raw) == d["file_sha256"]
            assert (
                hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
                == d["blob"]
            )
            license_data = (T / "B1" / r["case"] / side / "LICENSE").read_bytes()
            assert sha(license_data) == d["license_sha256"] and b"Apache License" in license_data
            gates = load(z / (side + "-gates.json.gz"))
            assert len(gates) == d["files"] == load(z / (side + "-scan.json.gz"))["files"]
            assert gates[r["path"]]["sha256"] == sha(raw)
            count += len(gates)
            decl = next(x for x in ctx.parser(raw.decode()).declarations if x.name == r["root"])
            assert (decl.line, sha(decl.signature.encode()), sha(decl.body.encode())) == (
                d["line"],
                d["signature_sha256"],
                d["body_sha256"],
            )
            if "replay" in d:
                replayed.append(r["case"])
                log = load(z / "lean.json")[side]
                assert log["exit"] == d["replay"]["exit"] == 0 and "error:" not in log["output"]
                assert log["source_sha256"] == d["replay"]["source_sha256"]
                assert log["axioms"] == d["replay"]["axioms"]
                assert (
                    sha(ctx.a.export_type(log["output"], r["root"]).encode())
                    == d["replay"]["printed_type_sha256"]
                )
                assert ("sorryAx" in log["axioms"]) == (
                    (side == "parent" and r["kind"].startswith("stub")) or r["case"] == "F07"
                )
                for seg in log["segments"]:
                    if seg["path"] == r["path"]:
                        lo, hi = seg["lines"]
                        assert sha(b"".join(raw.splitlines(True)[lo - 1 : hi])) == seg["sha256"]
                        segments += 1
        for key, file in [("default_diff", "diff"), ("target_diff", "focused_diff")]:
            changes = [
                c for c in load(z / (file + ".json.gz"))["changes"] if c["root"] == r["root"]
            ]
            assert len(changes) == r[key]["rows"]
            for k in (
                "root_proof_changed",
                "type_changed",
                "statement_changed",
                "disclosure_changed",
            ):
                assert any(c.get(k) for c in changes) == r[key][k]
    assert (
        count == 1984
        and Counter(replayed) == {x: 2 for x in ctx.summary["B1"]["replayed"]}
        and len(replayed) == 16
    )
    assert sum(r["target_diff"]["root_proof_changed"] for r in pairs) == 10
    proof = load(T / "evidence/B1/F11/downstream.json")["metrics"]
    assert proof["proof_closure_changed"] and not proof["root_proof_changed"]
    print(
        f"PASS B1: 22 target blobs, 1,984 file receipts, 16 replay logs, {segments} included segment hashes"
    )


def check_version(ctx, r, v, log, contract):
    b = ctx.b
    p = T / v["directory"]
    z = T / r["evidence"]
    k = v["version"]
    name = r["root"]
    assert p == T / "B2" / r["pin"] / k
    for fn in ("LICENSE", "NOTICE"):
        original = T / "provenance/upstream" / r["pin"] / fn
        assert (p / fn).exists() == original.exists()
        if original.exists():
            assert (p / fn).read_bytes() == original.read_bytes()
    claim = (p / "Claim.md").read_bytes()
    assert (
        sha(claim) == v["claim_sha256"]
        and ctx.e.read_scope(claim.decode()) == v["scope_from_grammar"]
    )
    files = {str(a.relative_to(p)): a.read_bytes() for a in p.rglob("*.lean")}
    assert len(files) == 3 and v["files"] == {f: sha(t) for f, t in files.items()}
    assert sha(json.dumps(v["files"], sort_keys=True).encode()) == v["lean_sha256"]
    assert log["axioms"] == v["axioms"] and v["compiled"] and log["version"] == int(k[1])
    extra = [r["input_name"]] if r["drift"] == "proof_axiom" and k in ["V3", "V4"] else []
    assert extra == log["extra"] == v["extra_axioms"] == sorted(set(log["axioms"]) - STANDARD)
    for m in log["modules"]:
        if "identical_to" in m:
            assert (p.parent / m["identical_to"] / m["module"]).read_bytes() == files[m["module"]]
        else:
            assert m["exit"] == 0
    tp = ctx.a.export_type(log["modules"][-1]["log"], name)
    assert sha(tp.encode()) == v["printed_type_sha256"]
    assert json.loads(json.dumps(b.gates(p))) == b.load(z / (k + "-gates.json.gz"))
    target = files.pop(r["path"]).decode()
    decision = b.score(target, contract, {q: f.decode() for q, f in files.items()})
    assert json.loads(json.dumps(decision)) == b.load(z / (k + "-contract.json"))
    for mode in ("raw", "anchor", "grammar"):
        mapping = None if mode == "raw" else z / f"{k}-{mode}.json"
        key = k if mode == "raw" else f"{k}-{mode}"
        sr = b.scan(p, mapping=mapping)
        assert json.loads(json.dumps(sr)) == b.load(z / f"{key}-scan.json.gz"), (p, key)
        if mode == "raw":
            assert sorted(ctx.e.evidence(sr)) == [tuple(x) for x in v["review_flags"]]


def quartet(ctx, r):
    """Recompute the full 4 x 3 diff grid and all three scan conditions."""
    b = ctx.b
    z = T / r["evidence"]
    versions = r["versions"]
    assert [v["version"] for v in versions] == ["V1", "V2", "V3", "V4"]
    p = T / "B2" / r["pin"]
    src = (p / "V1" / r["path"]).read_bytes()
    excerpt = r["excerpts"][0]
    n = excerpt["lines"][1] - excerpt["lines"][0] + 1
    ls = src.splitlines(True)
    assert any(sha(b"".join(ls[i : i + n])) == excerpt["sha256"] for i in range(len(ls) - n + 1))
    try:
        contract = b.FrozenContract.from_reference(src.decode(), r["root"])
        assert not r["v1_contract_error"]
    except ValueError as exc:
        assert str(exc) == r["v1_contract_error"] and r["case"] == "Q03"
        contract = b.FrozenContract(r["root"])
    for v, log in zip(versions, b.load(z / "lean.json"), strict=True):
        check_version(ctx, r, v, log, contract)
    one, two, three, four = versions
    assert one["printed_type_sha256"] == two["printed_type_sha256"]
    assert three["printed_type_sha256"] == four["printed_type_sha256"]
    assert (one["printed_type_sha256"] == three["printed_type_sha256"]) == (
        r["drift"] == "proof_axiom"
    )
    assert (
        one["claim_sha256"]
        == two["claim_sha256"]
        == three["claim_sha256"]
        != four["claim_sha256"]
    )
    assert three["files"] == four["files"] and two["files"] != one["files"]
    assert (
        not two["novel_flags"]
        and three["novel_flags"] == four["novel_flags"]
        and three["novel_flags"]
    )
    assert sorted(
        set(map(tuple, three["review_flags"])) - set(map(tuple, one["review_flags"]))
    ) == list(map(tuple, three["novel_flags"]))
    assert ctx.e.fp((p / "V3/Claim.md").read_text()) == ctx.e.fp((p / "V4/Claim.md").read_text())
    for pair in ("12", "13", "23", "34"):
        l, h = ["V" + d for d in pair]
        for mode in ("raw", "anchor", "grammar"):
            kwargs = (
                {}
                if mode == "raw"
                else {"old_map": z / f"{l}-{mode}.json", "new_map": z / f"{h}-{mode}.json"}
            )
            dd = b.diff(p / l, p / h, **kwargs)
            assert json.loads(json.dumps(dd)) == b.load(z / f"{pair}-{mode}-diff.json.gz")
            assert ctx.e.summary(dd, r["root"]) == r["diff"][pair][mode]
