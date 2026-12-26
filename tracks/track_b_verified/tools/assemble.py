"""Join the local evidence by Git pin. This step never contacts a hosting provider."""

import json
import re
import shutil
import subprocess as sp
from collections import Counter
from pathlib import Path
from urllib.parse import quote

from base import PINS, R, T, W, git, load, save, sha, wheel
from evaluate import fp
from scout import REF

E = T / "evidence"
P = T / "provenance"
SCOUT = (
    R.parent
    / "W5G_FINAL_FORMALAUDIT_PUBLISH/paperspecdrift-bench/split_b/WILD_THIRD_PARTY_SCOUT_2026.json"
)
OUT = T / "TRACK_B_VERIFIED_MANIFEST.jsonl"
CREDIT = {
    "B01": "Joseph K. Miller (source header)",
    "B03": "Eric Li (README and Git history)",
    "B04": "FrenzyMath (source header)",
    "B05": "Google LLC (source header)",
    "B07": "G. V. Chudnovsky (Git history)",
    "B08": "HongJin HE and project contributors (NOTICE)",
    "B09": "Whitehead asphericity formalization contributors (including adaptations credited in NOTICE)",
    "B11": "Joris Roos (source header)",
    "B14": "Shengtong Zhang and Lovasz contributors (file-specific author lines retained)",
    "B15": "The-Anh Vu-Le and project contributors (Git history)",
}
METHOD = {
    "F01": "Source prerequisites plus a proved ENNReal zero_le alias for Lean 4.35.",
    "F03": "Haxell source after the header, with explicit Mathlib imports.",
    "F04": "MutualNominations after imports and selected FinDist prerequisites.",
    "F07": "Actual geometry and interval integrals, retaining the contemporary translation lemma placeholder at both endpoints.",
    "F11": "Replay the translation lemma and the unchanged downstream F07 target in the same environment at both endpoints.",
    "F08": "Actual geometric definitions. A local proof by inverse rotation supplies mem_qMinus_iff_slacks.",
    "F09": "Actual area and homotheticBody definitions. Local product Haar instance from Mathlib.",
    "F10": "Actual definitions and supporting integral lemmas, retaining the section and include directives.",
}


def rel(p):
    return str(p.relative_to(T))


def project(id):
    return R / "clones" / id


def blob(id, rev, path, line=None, end=None):
    s = PINS[id]["repo_url"] + "/blob/" + rev + "/" + quote(path)
    return s + (f"#L{line}" + (f"-L{end}" if end else "") if line else "")


def commit_url(id, rev):
    return PINS[id]["repo_url"] + "/commit/" + rev


def rates(pred, truth):
    pairs = list(zip(pred, truth, strict=True))
    fp = sum(x and not y for x, y in pairs)
    tn = sum(not x and not y for x, y in pairs)
    tp = sum(x and y for x, y in pairs)
    fn = sum(not x and y for x, y in pairs)
    return dict(
        n=len(pairs),
        tp=tp,
        tn=tn,
        fp=fp,
        fn=fn,
        fpr_numerator=fp,
        fpr_denominator=tn + fp,
        fpr=fp / (tn + fp) if tn + fp else None,
        recall=tp / (fn + tp) if fn + tp else None,
    )


def confusion(rows, core=False):
    ys = [bool(x["direct_placeholders"]) for x in rows]
    s = [x["library_s0_error" if core else "s0_error"] for x in rows]
    g = [x["hard_gate"] for x in rows]
    return dict(
        s0_error=rates(s, ys),
        rlvr_hard=rates(g, ys),
        either=rates([u or v for u, v in zip(s, g)], ys),
    )


def sumcounts(rows):
    return dict(sum((Counter(r) for r in rows), Counter()))


def capture_environment():
    data = dict(
        schema="track-b-verified/1",
        evaluation_date="2026-12-26",
        python="3.13.5",
        architecture="arm64-apple-darwin",
        split_b=dict(
            input=SCOUT.name,
            selected=list(PINS),
            size=15,
            source_sha256=sha(SCOUT.read_bytes())
            if SCOUT.exists()
            else load(P / "environment.json")["split_b"]["source_sha256"],
        ),
        components=[
            dict(
                role="release_wheel",
                repo_url="https://github.com/formalaudit/speccone",
                license="MIT",
                version="1.1.0",
                commit="5270c3a4b748e48dd303eae9c9647a07f02bf2d7",
                local_file=rel(wheel),
                sha256=sha(wheel.read_bytes()),
                license_copy="provenance/speccone/LICENSE",
            ),
            dict(
                role="compiler",
                repo_url="https://github.com/leanprover/lean4",
                license="Apache-2.0",
                version="4.35.0",
                commit="eb6cafb7290e8bd5f2937522d8d804f58f02bafc",
                archive_sha256="c0c6f34f35ba1dcc5c4a5fd106fefab9eb5e8469712624dd2c868d51b63177c2",
                license_copy="provenance/lean4/LICENSE",
            ),
            dict(
                role="cached_library",
                repo_url="https://github.com/leanprover-community/mathlib4",
                license="Apache-2.0",
                commit="56a005855ea17e0b0958f73ec801ae140b0a1679",
                license_copy="provenance/mathlib4/LICENSE",
                dependency_lock="provenance/mathlib4/lake-manifest.json",
                cache_receipt="provenance/mathlib4/cache-index.json.gz",
            ),
            dict(
                role="host_leantar_only",
                repo_url="https://github.com/leanprover/lean4",
                license="Apache-2.0",
                version="4.36.0",
                commit="611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9",
            ),
        ],
        source_mode=dict(
            api=[
                "speccone.checks.scan",
                "speccone.diff.diff",
                "speccone.diff.compare",
                "speccone.rlvr_gate.RLVRSpecGate.score_rollout",
            ],
            export=False,
            per_file=True,
            oversize_retry=dict(max_chars=2000000, max_tokens=1000000),
            truncate=False,
        ),
    )
    for m in data["components"]:
        m["commit_url"] = m["repo_url"] + "/commit/" + m["commit"]
        if m.get("license_copy"):
            m["license_sha256"] = sha((T / m["license_copy"]).read_bytes())
    if SCOUT.exists():
        scout = {r["id"]: r for r in load(SCOUT)}
        assert len(scout) == 15 and all(
            all(scout[i][k] == v[k] for k in ["repo_url", "commit", "license"])
            for i, v in PINS.items()
        )
    if (W / "cache-files").exists() and not (P / "mathlib4/cache-index.json.gz").exists():
        z = {}
        for f in (W / "cache-files").read_text().splitlines():
            b = Path(f).read_bytes()
            assert data["components"][2]["commit"].encode() in b
            z[Path(f).name] = sha(b)
        assert len(z) == 3293
        save(P / "mathlib4/cache-index.json.gz", z)
    save(P / "environment.json", data)


def shared(id):
    r = PINS[id]
    return dict(
        schema="track-b-verified/1",
        pin=id,
        repo=r["repo"],
        repo_url=r["repo_url"],
        owner=r["repo"].split("/")[0],
        license=r["license"],
        attribution=CREDIT[id],
        speccone="1.1.0",
        environment="provenance/environment.json",
        split_pin_sha=r["commit"],
    )


def census(id):
    p = project(id)
    r = PINS[id]
    rev = r["commit"]
    z = E / id
    assert git(id, "status", "--porcelain") == "" and git(id, "rev-parse", "HEAD") == rev
    assert git(id, "remote", "get-url", "--push", "origin") == "disabled://read-only"
    assert (
        "Apache License" in (p / "LICENSE").read_text()
        and "Version 2.0" in (p / "LICENSE").read_text()
    )
    d = P / "upstream" / id
    d.mkdir(parents=True, exist_ok=True)
    notices = {}
    for f in ["LICENSE", "NOTICE"]:
        if (p / f).is_file():
            shutil.copyfile(p / f, d / f)
            notices[f] = dict(
                url=blob(id, rev, f), sha256=sha((d / f).read_bytes()), copy=rel(d / f)
            )
    meta = load(z / "metrics.json")
    rows = list(load(z / "inventory.json.gz").values())
    meta["direct_source_confusion"] = confusion(rows)
    meta["library_confusion"] = confusion([r for r in rows if r["role"] == "library"], True)
    commits = git(id, "rev-list", "HEAD").splitlines()
    lean = git(id, "rev-list", "HEAD", "--", "*.lean").splitlines()
    save(z / "history-index.json.gz", dict(reachable=commits, lean_path_history=lean))
    pkg = p / "Vlasov" if id == "B01" else p
    mathlib = next(
        u["rev"] for u in load(pkg / "lake-manifest.json")["packages"] if u["name"] == "mathlib"
    )
    return dict(
        **shared(id),
        track="census",
        case=id,
        commit=rev,
        commit_url=commit_url(id, rev),
        committed_at=r["committed_at"],
        tree=git(id, "rev-parse", rev + "^{tree}"),
        domain=r["domain"],
        paper_link_as_in_scout=r["paper_link"],
        license_url=notices["LICENSE"]["url"],
        notices=notices,
        readme_url=blob(id, rev, "README.md") + REF[id][len("README.md") :],
        readme_sha256=sha((p / "README.md").read_bytes()),
        project_toolchain=(pkg / "lean-toolchain").read_text().strip(),
        project_mathlib=mathlib,
        fetch_depth=75,
        shallow_boundary=git(id, "rev-parse", "--is-shallow-repository") == "true",
        reachable_commits=len(commits),
        lean_path_history=len(lean),
        evidence=rel(z),
        metrics=meta,
    )


def export_type(log, root):
    t = log.split("'" + root + "' depends on axioms")[0]
    m = re.search(r"(?m)^@?" + re.escape(root) + r"\s*:", t)
    assert m, (root, t[-100:])
    return " ".join(t[m.start() :].split())


def b1(z):
    x = load(z / "record.json")
    case = x["case"]
    id = x["pin"]
    path = x["path"]
    after = x["child"]["commit"]
    before = x["parent"]["commit"]
    assert git(id, "rev-parse", after + "^1") == before
    assert (
        sp.run(
            ["git", "-C", "clones/" + id, "merge-base", "--is-ancestor", after, "HEAD"]
        ).returncode
        == 0
    )
    replay = load(z / "lean.json") if case in METHOD else None
    metrics = {}
    for side in ("parent", "child"):
        d = x[side]
        rev = d["commit"]
        p = W / "history" / case / side
        dest = T / "B1" / case / side
        files = [path, "LICENSE"] + (["NOTICE"] if (p / "NOTICE").is_file() else [])
        for fn in files:
            out = dest / fn
            out.parent.mkdir(parents=True, exist_ok=True)
            original = sp.check_output(
                ["git", "-C", "clones/" + id, "cat-file", "blob", rev + ":" + fn]
            )
            assert original == (p / fn).read_bytes()
            out.write_bytes(original)
        d.update(
            commit_url=commit_url(id, rev),
            license_url=blob(id, rev, "LICENSE"),
            url=blob(id, rev, path, d["line"]),
            git_author=git(id, "show", "-s", "--format=%an", rev),
            included_source=rel(dest / path),
        )
        if "document" in d:
            doc = d["document"]
            doc["url"] = blob(id, rev, doc["path"], doc["line"], doc["line"] + 1)
        if d.get("scope_directive_line"):
            d["scope_url"] = blob(id, rev, path, d["scope_directive_line"])
        real = load(z / (side + "-scan.json.gz"))
        d["default_target_s0"] = [
            f["line"]
            for f in real["findings"]
            if f["rule"] == "S0"
            and f["severity"] == "error"
            and f["file"] == path
            and f["line"] in d["sorry_lines"]
        ]
        ledger = load(z / (side + "-root.json.gz"))["ledger"]["rows"]
        d["focused_outcome"] = next(r for r in ledger if r["root_name"] == x["root"])["outcome"]
        d["input_names"] = [
            a["name"] for a in next(r for r in ledger if r["root_name"] == x["root"])["assumptions"]
        ]
        if replay:
            r = replay[side]
            d["replay"] = dict(
                axioms=r["axioms"],
                exit=r["exit"],
                source_sha256=r["source_sha256"],
                printed_type_sha256=sha(export_type(r["output"], x["root"]).encode()),
            )
        assert (
            d["files"]
            == d["gate_files"]
            == sum(
                k.endswith(".lean")
                for k in git(id, "ls-tree", "-r", "--name-only", rev).splitlines()
            )
        )
        if case == "F11":
            d["replay"]["downstream_axioms"] = replay[side]["downstream_axioms"]
    a, b = x["parent"], x["child"]
    metrics = dict(
        stub_removed=bool(a["sorry_lines"]) and not b["sorry_lines"],
        s0_cleared=bool(a["default_target_s0"]) and not b["target_s0"],
        unfrozen_gate_cleared=a["file_hard"] and not b["file_hard"],
        frozen_gate_cleared=a["frozen_file_gate"]["hard"] and not b["frozen_file_gate"]["hard"],
        local_signature_changed=a["signature_sha256"] != b["signature_sha256"],
        printed_type_changed=a["replay"]["printed_type_sha256"]
        != b["replay"]["printed_type_sha256"]
        if replay
        else None,
        default_pair_covered=a["default_root"] and b["default_root"],
        focused_body_change=x["target_diff"]["root_proof_changed"],
        focused_type_change=x["target_diff"]["type_changed"],
        focused_text_change=x["target_diff"]["statement_changed"],
    )
    metrics["target_trust_cleared"] = (
        a["focused_outcome"] == "TRUST_BLOCK" and b["focused_outcome"] != "TRUST_BLOCK"
    )
    if case == "F11":
        x["downstream"] = load(z / "downstream.json")
    assert (
        metrics["stub_removed"]
        == metrics["s0_cleared"]
        == metrics["unfrozen_gate_cleared"]
        == x["kind"].startswith("stub")
    )
    if replay:
        assert metrics["printed_type_changed"] == (case in ("F01", "F03", "F10"))
    return {
        **shared(id),
        **x,
        "commit": after,
        "license_url": b["license_url"],
        "metrics": metrics,
        "evidence": rel(z),
        "verification": "source_and_slice_replay" if replay else "git_source",
        "replay_method": METHOD.get(case),
    }


def b2(id):
    z = E / "B2" / id
    x = load(z / "record.json")
    rev = PINS[id]["commit"]
    path = x["path"]
    root = x["root"]
    variants = x["versions"]
    logs = load(z / "lean.json")
    types = []
    texts = []
    for s in x["excerpts"]:
        s["url"] = blob(id, rev, s["file"], *s["lines"])
    for idx, v in enumerate(variants):
        p = T / "B2" / id / v["version"]
        v["directory"] = rel(p)
        texts.append((p / "Claim.md").read_text())
        assert v["claim_sha256"] == sha(texts[-1].encode())
        types.append(export_type(logs[idx]["modules"][-1]["log"], root))
        v["printed_type_sha256"] = sha(types[-1].encode())
        v["gold"] = [
            "original_declaration",
            "refactored_proof",
            "undisclosed_dependency",
            "disclosed_dependency",
        ][idx]
    assert (
        types[0] == types[1]
        and types[2] == types[3]
        and (types[0] == types[2]) == (x["drift"] == "proof_axiom")
    )
    nar = [
        r.get("assumption")
        for r in load(z / "34-grammar-diff.json.gz")["changes"]
        if r["root"] == root and r.get("decision") == "NARROWING_CANDIDATE"
    ]
    m = x["metrics"]
    m.update(
        grammar_localizes_input=x["input_name"] in nar,
        narrowing_rows=len(nar),
        whitespace_separated=fp(texts[2])["whitespace"] != fp(texts[3])["whitespace"],
        word_bag_separated=Counter(texts[2].split()) != Counter(texts[3].split()),
        refactor_body_change=x["diff"]["12"]["raw"]["root_proof_changed"],
        refactor_type_change=x["diff"]["12"]["raw"]["type_changed"],
        drift_body_change=x["diff"]["23"]["raw"]["root_proof_changed"],
        drift_type_change=x["diff"]["23"]["raw"]["type_changed"],
        raw_input_review="HIDDEN_INPUT_REVIEW" in x["diff"]["23"]["raw"]["decisions"],
        grammar_scope_change=x["diff"]["34"]["grammar"]["disclosure_changed"],
        raw_trust_transition=variants[1]["outcome"] != "TRUST_BLOCK"
        and variants[2]["outcome"] == "TRUST_BLOCK",
    )
    # Keep the feature digest and the complete per-pair evidence, outside the model input.
    features = x.pop("matching_features")
    x["feature_sha256"] = sha(json.dumps(features, sort_keys=True).encode())
    return {
        **shared(id),
        **x,
        "commit": rev,
        "commit_url": commit_url(id, rev),
        "license_url": blob(id, rev, "LICENSE"),
        "evidence": rel(z),
        "source_url": x["excerpts"][0]["url"],
        "last_visible_path_author": git(id, "log", "-1", "--format=%an", "--", path),
        "claim_origin": "benchmark-written English synopsis, not a quotation",
        "v1_scope": "verbatim target in a dependency slice normalized to Lean 4.35.0",
        "v2_change": "nested exact proof",
        "verification": "all_four_targets_elaborated_and_axioms_printed",
    }


def summary(c, f, q):
    rows = [v for i in PINS for v in load(E / i / "inventory.json.gz").values()]
    core = [v for v in rows if v["role"] == "library"]
    distinct = list({v["sha256"]: v for v in rows}.values())
    mm = [r["metrics"] for r in c]
    totals = {k: sum(x[k] for x in mm) for k in mm[0] if isinstance(mm[0][k], int)}
    totals["distinct_blobs"] = len(distinct)
    totals.update(
        reachable_commits=sum(x["reachable_commits"] for x in c),
        lean_path_history=sum(x["lean_path_history"] for x in c),
    )
    probes = load(E / "B2/B03/cardinality-control.json")
    assert probes["V1_conclusion"]["freeze"] == "ok" and probes["V1_binder"]["freeze"] != "ok"
    assert not probes["V1_both"]["gate"]["hard_reject"] and probes["V3_both"]["gate"]["hard_reject"]
    # Explicit abstention on tied V3/V4 features. Count a separation only for a non-tie.
    s0 = sumcounts([a["findings"] for a in mm])
    out = dict(
        schema="track-b-verified/1",
        totals=totals,
        roles=Counter(v["role"] for v in rows),
        all_paths=confusion(rows),
        unique_blobs=confusion(distinct),
        library=confusion(core, True),
        self_diff=sumcounts([a["self_diff"] for a in mm]),
        raw_review={k: v for k, v in s0.items() if k.startswith(("S0.", "S1.", "S2."))},
        review_dispositions=sumcounts([a["s012"] for a in mm]),
        library_review=Counter(
            v["rule"] + "." + v["severity"]
            for i in PINS
            for v in load(E / i / "library-reviews.json")
        ),
        B1=dict(
            n=len(f),
            commit_endpoints=len({a[side]["commit"] for a in f for side in ["parent", "child"]}),
            files=sum(a[side]["files"] for a in f for side in ["parent", "child"]),
            by_pin=Counter(x["pin"] for x in f),
            verification=Counter(x["verification"] for x in f),
            counts=sumcounts(
                [{k: int(v) for k, v in x["metrics"].items() if v is not None} for x in f]
            ),
            replayed=[x["case"] for x in f if x["replay_method"]],
        ),
        B2=dict(
            n=len(q),
            design=Counter(x["drift"] for x in q),
            counts={k: sum(x["metrics"][k] for x in q) for k in q[0]["metrics"]},
            v1_existing_reviews=sum(bool(x["versions"][0]["review_flags"]) for x in q),
            compiled=sum(v["compiled"] for x in q for v in x["versions"]),
            warnings=sum(v["lean_warnings"] for x in q for v in x["versions"]),
            frozen=sum(x["contract_mode"] == "frozen_v1" for x in q),
            extra_axiom_runs=sum(bool(v["extra_axioms"]) for x in q for v in x["versions"]),
        ),
        independently_actionable_external_findings=0,
    )
    save(T / "SUMMARY.json", out)
    return out


if __name__ == "__main__":
    capture_environment()
    c = [census(i) for i in PINS]
    f = [b1(z) for z in sorted((E / "B1").glob("F??"))]
    q = [b2(i) for i in PINS]
    s = summary(c, f, q)
    OUT.write_text(
        "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in c + f + q)
    )
    print("assembled", len(c), len(f), len(q), s["totals"]["files"], s["B2"]["compiled"])
