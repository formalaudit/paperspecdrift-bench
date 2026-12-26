"""Read-only integrity and result checks. Optional --seal records checksums after all tests."""

import gzip
import hashlib
import json
import re
import subprocess as sp
import sys
from collections import Counter

from assemble import OUT, E, P, confusion, export_type
from base import PINS, R, T, W, git, load, sha
from evaluate import evidence, fp, read_scope
from speccone.parser import parse_source

assert __debug__, "Run without -O"


def rows(p):
    return [json.loads(l) for l in p.read_text().splitlines()]


def sha1(x):
    return bool(re.fullmatch("[a-f0-9]{40}", x))


def oid(b):
    return hashlib.sha1(b"blob " + str(len(b)).encode() + b"\x00" + b).hexdigest()


def blobs(id, rev):
    raw = sp.check_output(["git", "-C", "clones/" + id, "ls-tree", "-rz", rev]).split(b"\x00")
    return {
        r.split(b"\t", 1)[1].decode(): r.split(b"\t", 1)[0].split()[-1].decode() for r in raw if r
    }


def gate_check(z, g, h):
    assert set(g) == set(k for k in h if k.endswith(".lean"))
    # Check the exact Git content against the run receipts, in one local read per unique blob.
    req = list(dict.fromkeys(h[p] for p in g))
    proc = sp.Popen(
        ["git", "-C", "clones/" + z, "cat-file", "--batch"], stdin=sp.PIPE, stdout=sp.PIPE
    )
    raw, _ = proc.communicate(("\n".join(req) + "\n").encode())
    assert proc.returncode == 0
    digests = {}
    pos = 0
    for ident in req:
        j = raw.index(b"\n", pos)
        i, typ, n = raw[pos:j].split()
        assert i.decode() == ident and typ == b"blob"
        data = raw[j + 1 : j + 1 + int(n)]
        assert oid(data) == ident
        digests[ident] = sha(data)
        pos = j + 2 + int(n)
    assert all(g[p]["sha256"] == digests[h[p]] for p in g)


def actual_changes(dd, n):
    return [r for r in dd["changes"] if r["root"] == n]


manifest = rows(OUT)
c, f, q = [[r for r in manifest if r["track"] == k] for k in ("census", "B1", "B2")]
assert [len(c), len(f), len(q)] == [10, 11, 10]
assert len({r["case"] for r in manifest}) == 31
assert len({r["owner"].lower() for r in c}) == len({r["owner"].lower() for r in q}) == 10
assert len({r[k]["commit"] for r in f for k in ("parent", "child")}) == 22
assert all(
    r["repo_url"] == PINS[r["pin"]]["repo_url"]
    and sha1(r["commit"])
    and r["speccone"] == "1.1.0"
    and r["license"] == "Apache-2.0"
    and r["license_url"].endswith("/" + r["commit"] + "/LICENSE")
    for r in manifest
)
env = load(P / "environment.json")
for m in env["components"]:
    assert sha1(m["commit"]) and m["license"] in ("MIT", "Apache-2.0")
    if "license_copy" in m:
        assert m["license_sha256"] == sha((T / m["license_copy"]).read_bytes())
s = load(T / "SUMMARY.json")
allrows = []
search = Counter()
selfdiff = Counter()
finds = Counter()
for r in c:
    i = r["pin"]
    z = T / r["evidence"]
    base = R / "clones" / i
    assert git(i, "status", "--porcelain") == "" and git(i, "rev-parse", "HEAD") == r["commit"]
    assert git(i, "remote", "get-url", "origin") == r["repo_url"] + ".git"
    assert git(i, "remote", "get-url", "--push", "origin") == "disabled://read-only"
    assert git(i, "rev-parse", "HEAD^{tree}") == r["tree"]
    for fn, v in r["notices"].items():
        assert (base / fn).read_bytes() == (T / v["copy"]).read_bytes() and sha(
            (base / fn).read_bytes()
        ) == v["sha256"]
    assert sha((base / "README.md").read_bytes()) == r["readme_sha256"]
    g = load(z / "gates.json.gz")
    inv = load(z / "inventory.json.gz")
    gate_check(i, g, blobs(i, r["commit"]))
    assert set(g) == set(inv)
    for mode, review in [
        ("scan", "reviews"),
        ("library-scan", "library-reviews"),
        ("natural-target", "natural-reviews"),
    ]:
        sc = load(z / (mode + ".json.gz"))
        reviews = load(z / (review + ".json"))
        assert len(reviews) == sum(a["rule"] in ("S0", "S1", "S2") for a in sc["findings"])
        for a in reviews:
            ln = (base / a["path"]).read_text().splitlines()[a["line"] - 1]
            assert a["decision"] and sha(ln.encode()) == a["line_sha256"]
            if mode == "scan":
                finds[a["rule"] + "." + a["severity"]] += 1
        if mode == "natural-target":
            assert r["metrics"]["named_natural_root"] in sc["headlines"]
    for path, a in inv.items():
        data = (base / path).read_bytes()
        assert (
            sha(data) == g[path]["sha256"] == a["sha256"]
            and g[path]["hard_reject"] == a["hard_gate"]
        )
        pos = [l for l, w, d in a["token_audit"] if d == "placeholder"]
        assert len(pos) == a["direct_placeholders"]
        assert all("sorry" in data.decode().splitlines()[l - 1] for l in pos)
        if pos:
            assert a["role"] in ["challenge", "challenge_package"]
        search.update([a["role"]])
        allrows.append(a)
    for x in load(z / "self_diff.json.gz")["changes"]:
        assert not any(v for k, v in x.items() if k.endswith("_changed"))
        selfdiff[x["change"]] += 1
assert finds == s["raw_review"] and search == s["roles"] and selfdiff == s["self_diff"]
assert len(allrows) == 1041 and sum(r["lines"] for r in allrows) == 274574
assert s["all_paths"] == confusion(allrows)
assert s["library"] == confusion([v for v in allrows if v["role"] == "library"], True)
assert s["unique_blobs"] == confusion(list({v["sha256"]: v for v in allrows}.values()))
assert s["library"]["s0_error"]["fp"] == 1 and s["library"]["rlvr_hard"]["fp"] == 0
assert s["all_paths"]["s0_error"]["fp"] == s["all_paths"]["rlvr_hard"]["fp"] == 2
assert s["all_paths"]["either"]["fp"] == 3 and s["all_paths"]["either"]["tp"] == 10
print("PASS census, labels, self-diff, Git objects, 10 remotes and licenses", flush=True)
history = 0
replayed = 0
stubs = 0
types = []
sig = []
for r in f:
    z = T / r["evidence"]
    id = r["pin"]
    case = r["case"]
    stub = r["kind"].startswith("stub")
    assert r["parent"]["commit"] == git(id, "rev-parse", r["child"]["commit"] + "^1")
    assert r["author"] == git(id, "log", "-1", "--format=%an", r["child"]["commit"])
    assert r["subject"] == git(id, "log", "-1", "--format=%s", r["child"]["commit"])
    stubs += int(stub)
    for side in ("parent", "child"):
        d = r[side]
        h = blobs(id, d["commit"])
        src = T / d["included_source"]
        assert oid(src.read_bytes()) == d["blob"] == h[r["path"]]
        assert sha(src.read_bytes()) == d["file_sha256"]
        license_bytes = (T / "B1" / case / side / "LICENSE").read_bytes()
        assert (
            sha(license_bytes) == d["license_sha256"]
            and oid(license_bytes) == h["LICENSE"]
            and b"Apache License" in license_bytes
        )
        g = load(z / (side + "-gates.json.gz"))
        gate_check(id, g, h)
        assert len(g) == d["files"] == load(z / (side + "-scan.json.gz"))["files"]
        history += len(g)
        a = next(a for a in parse_source(src.read_text()).declarations if a.name == r["root"])
        assert (
            a.line == d["line"]
            and sha(a.signature.encode()) == d["signature_sha256"]
            and sha(a.body.encode()) == d["body_sha256"]
        )
        assert (
            (stub and side == "parent")
            == bool(re.search(r"(?m)^\s*sorry\s*$", a.body))
            == d["file_hard"]
        )
        if stub and side == "parent":
            assert (
                d["target_s0"] == d["default_target_s0"] == d["sorry_lines"]
                and len(d["sorry_lines"]) == 1
            )
        if "document" in d:
            doc = d["document"]
            raw = sp.check_output(
                ["git", "-C", "clones/" + id, "cat-file", "blob", d["commit"] + ":" + doc["path"]]
            )
            assert sha(raw) == doc["sha256"] and doc["quote"].encode() in raw
        if "replay" in d:
            replayed += 1
            log = load(z / "lean.json")[side]
            assert log["exit"] == 0 and "error:" not in log["output"]
            assert (
                log["axioms"] == d["replay"]["axioms"]
                and sha(export_type(log["output"], r["root"]).encode())
                == d["replay"]["printed_type_sha256"]
            )
            assert ("sorryAx" in log["axioms"]) == ((side == "parent" and stub) or case == "F07")
            if case == "F11":
                assert ("sorryAx" in log["downstream_axioms"]) == (side == "parent")
            for v in log["segments"]:
                p = W / "history" / case / side / v["path"]
                if p.is_file():
                    raw = p.read_bytes()
                else:
                    raw = sp.check_output(
                        ["git", "-C", "clones/" + id, "cat-file", "blob", h[v["path"]]]
                    )
                a, b = v["lines"]
                assert (
                    oid(raw) == h[v["path"]]
                    and sha(b"".join(raw.splitlines(True)[a - 1 : b])) == v["sha256"]
                )
            replay_input = W / (case + "-" + side + ".lean")
            if replay_input.exists():
                assert sha(replay_input.read_bytes()) == log["source_sha256"]
    for typ, name in [("default", "diff"), ("target", "focused_diff")]:
        cs = actual_changes(load(z / (name + ".json.gz")), r["root"])
        m = r[typ + "_diff"]
        assert len(cs) == m["rows"]
        for k in ("type_changed", "root_proof_changed", "statement_changed", "disclosure_changed"):
            assert m[k] == any(v.get(k) for v in cs)
    assert r["target_diff"]["root_proof_changed"] == (case != "F02")
    if r["target_diff"]["type_changed"]:
        types.append(case)
    if r["metrics"]["printed_type_changed"]:
        sig.append(case)
assert types == ["F01", "F03", "F06"] and sig == ["F01", "F03", "F10"]
assert history == 1984 and replayed == 16 and stubs == 9
probe = load(E / "B1/F11/downstream.json")
assert not probe["metrics"]["root_proof_changed"] and probe["metrics"]["proof_closure_changed"]
assert (
    probe["sides"]["parent"]["outcome"] == "TRUST_BLOCK"
    and probe["sides"]["child"]["outcome"] == "REVIEW"
)
print(
    "PASS 11 first-parent pairs, 1984 historical file checks, 16 replay logs, downstream control",
    flush=True,
)
n = 0
locations = 0
warnings = 0
for r in q:
    id = r["pin"]
    z = T / r["evidence"]
    p = R / "clones" / id
    root = r["root"]
    ex = r["excerpts"][0]
    for v in r["excerpts"]:
        a, b = v["lines"]
        body = b"".join((p / v["file"]).read_bytes().splitlines(True)[a - 1 : b])
        assert sha(body) == v["sha256"]
        if v == ex:
            assert body in (T / r["versions"][0]["directory"] / r["path"]).read_bytes()
    texts = []
    sources = []
    tps = []
    signals = []
    scopes = []
    logs = load(z / "lean.json")
    for v, log in zip(r["versions"], logs, strict=True):
        t = T / v["directory"]
        key = v["version"]
        claim = (t / "Claim.md").read_bytes()
        texts.append(claim)
        scopes.append(read_scope(claim.decode()))
        assert sha(claim) == v["claim_sha256"]
        for fn in ("LICENSE", "NOTICE"):
            if (p / fn).is_file():
                assert (t / fn).read_bytes() == (p / fn).read_bytes()
        src = {str(a.relative_to(t)): a.read_bytes() for a in t.rglob("*.lean")}
        assert len(src) == 3 and not any(
            re.search(rb"\b(sorry|sorryAx|admit)\b", b) for b in src.values()
        )
        sources.append(src)
        assert {a: sha(b) for a, b in src.items()} == v["files"]
        assert sha(json.dumps(v["files"], sort_keys=True).encode()) == v["lean_sha256"]
        assert (
            log["extra"]
            == v["extra_axioms"]
            == ([r["input_name"]] if key in ("V3", "V4") and r["drift"] == "proof_axiom" else [])
        )
        for m in log["modules"]:
            if "identical_to" in m:
                assert (t.parent / m["identical_to"] / m["module"]).read_bytes() == src[m["module"]]
            else:
                assert m["exit"] == 0
        tps.append(export_type(log["modules"][-1]["log"], root))
        assert sha(tps[-1].encode()) == v["printed_type_sha256"]
        gs = load(z / (key + "-gates.json.gz"))
        assert len(gs) == 3 and all(g["sha256"] == v["files"][a] for a, g in gs.items())
        assert v["contract_hard"] == load(z / (key + "-contract.json"))["hard_reject"]
        scanres = load(z / (key + "-scan.json.gz"))
        signals.append(evidence(scanres))
        assert sorted(signals[-1] - signals[0]) == [tuple(j) for j in v["novel_flags"]]
        n += 1
        warnings += v["lean_warnings"]
    assert (
        tps[0] == tps[1]
        and tps[2] == tps[3]
        and (tps[0] == tps[2]) == (r["drift"] == "proof_axiom")
    )
    assert sources[2] == sources[3] and sources[0] != sources[1] and sources[1] != sources[2]
    assert texts[0] == texts[1] == texts[2] and texts[2] != texts[3]
    assert fp(texts[2].decode()) == fp(texts[3].decode())
    assert re.sub(rb"[a-zA-Z]", b"_", texts[2]) == re.sub(rb"[a-zA-Z]", b"_", texts[3])
    assert Counter(texts[2].split()) == Counter(texts[3].split()) and scopes == [
        "full",
        "full",
        "full",
        "reduction",
    ]
    assert signals[1] == signals[0] and signals[2] == signals[3] and signals[2] - signals[1]
    assert any(r["input_name"] in a[2] or r["input_name"] in a[3] for a in signals[2] - signals[1])
    for pair, tests in r["diff"].items():
        for test, obs in tests.items():
            dd = actual_changes(load(z / (pair + "-" + test + "-diff.json.gz")), root)
            assert dd and sorted({a["change"] for a in dd}) == obs["changes"]
            if pair == "34" and test == "grammar":
                locations += sum(
                    v.get("assumption") == r["input_name"]
                    and v.get("decision") == "NARROWING_CANDIDATE"
                    for v in dd
                )
assert n == 40 and locations == 7 and warnings == 14
print(
    "PASS 40 Lean targets, 120 files, 120 paired diff runs, 10 punctuation and unordered-word ties",
    flush=True,
)


def included(p):
    return (
        p.is_file() and p.name not in ("SHA256SUMS", ".DS_Store") and "__pycache__" not in p.parts
    )


pairs = load(E / "B2/paired-control.json")
assert len(pairs) == 10 and len({x["pin"] for x in pairs}) == 10
assert sum(x["gold"][0] == "disclosed" for x in pairs) == 5
assert all(
    all(v for k, v in x.items() if k.endswith("_tie")) and x["assisted"] == x["gold"] for x in pairs
)
files = sorted(p for p in T.rglob("*") if included(p))
for p in files:
    assert not p.is_symlink()
    if p.suffix in (".json", ".jsonl", ".gz"):
        b = gzip.decompress(p.read_bytes()) if p.suffix == ".gz" else p.read_bytes()
        assert b"/Users/" not in b and b"Authorization: Bearer" not in b
        if p.suffix != ".jsonl":
            json.loads(b)
checks = "".join(sha(p.read_bytes()) + "  " + str(p.relative_to(T)) + "\n" for p in files)
if "--seal" in sys.argv:
    (T / "SHA256SUMS").write_text(checks)
assert (T / "SHA256SUMS").read_text() == checks
print("PASS", len(files), "file checksums, manifest SHA-256", sha(OUT.read_bytes()))
