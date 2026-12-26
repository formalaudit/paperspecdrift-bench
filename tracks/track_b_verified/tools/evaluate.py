"""Paired tests. Use the release as shipped. External mappings are never part of a Lean input."""

import json
import re
import unicodedata
from collections import Counter

from base import FrozenContract, T, diff, gates, load, save, scan, score, sha
from quartets import CASES, B, anchors
from speccone.parser import parse_repo


def evidence(r):
    return {
        (f["rule"], f["file"], f["declaration"], f["message"])
        for f in r["findings"]
        if f["rule"] in ("S0", "S1", "S2") and f["severity"] != "note"
    }


def summary(d, n):
    rows = [r for r in d["changes"] if r["root"] == n]
    assert rows
    return dict(
        changes=sorted(set(r["change"] for r in rows)),
        decisions=sorted(set(r["decision"] for r in rows if "decision" in r)),
        **{
            k: any(r.get(k) for r in rows)
            for k in (
                "root_proof_changed",
                "type_changed",
                "disclosure_changed",
                "statement_changed",
                "proof_changed",
            )
        },
    )


def read_scope(text):
    """A grammar for these templated English sentences, not an open-domain claim classifier."""
    phrase = re.search(r"\. We (\w+) ", text).group(1)
    return dict(
        assume="reduction",
        posit="reduction",
        postulate="reduction",
        derive="full",
        prove="full",
        establish="full",
    )[phrase]


def fp(text):
    return dict(
        punctuation=[
            (i, ch) for i, ch in enumerate(text) if unicodedata.category(ch).startswith("P")
        ],
        whitespace=[i for i, c in enumerate(text) if c.isspace()],
        bytes=len(text.encode()),
        word_bag=Counter(re.findall("[A-Za-z]+", text.lower())),
        lengths=list(map(len, text.split())),
        sentences=len(re.findall(r"[.?!]", text)),
    )


def evaluate(id):
    path, n, im, ns, _, _, rng, kind, extra, binder, rp, repl, thm, aux, verbs = CASES[id]
    name = ns + "." + n
    path += ".lean"
    z = T / "evidence/B2" / id
    compiled = load(z / "lean.json")
    results = []
    trees = {}
    maps = {}
    flags = {}
    sigs = {}
    statements = {}
    claims = {}
    frozen_issue = None
    try:
        contract = FrozenContract.from_reference((B / id / "V1" / path).read_text(), name)
    except ValueError as ex:
        frozen_issue = str(ex)
        contract = FrozenContract(name)
    for i in range(1, 5):
        k = "V" + str(i)
        p = B / id / k
        trees[k] = p
        c = (p / "Claim.md").read_text().rstrip()
        claims[k] = c
        files = {str(q.relative_to(p)): q.read_text() for q in sorted(p.rglob("*.lean"))}
        hashes = {k: sha(v.encode()) for k, v in files.items()}
        lean_sha = sha(json.dumps(hashes, sort_keys=True).encode())
        sr = scan(p)
        save(z / (k + "-scan.json.gz"), sr)
        flags[k] = evidence(sr)
        assert name in sr["headlines"]
        row = next(r for r in sr["ledger"]["rows"] if r["root_name"] == name)
        sigs[k] = row["source_type_hash"]
        decl = next(d for d in parse_repo(p).decls.values() if d.name == name)
        statements[k] = decl.signature
        g = gates(p)
        save(z / (k + "-gates.json.gz"), g)
        ft = score(files[path], contract, {q: v for q, v in files.items() if q != path})
        save(z / (k + "-contract.json"), ft)
        maps[k] = {}
        for t, scope in [("anchor", "unclear"), ("grammar", read_scope(c))]:
            mp = z / (k + "-" + t + ".json")
            save(
                mp,
                [
                    dict(
                        file="Claim.md",
                        scope=scope,
                        clause="main",
                        quote=c,
                        roots=[name],
                        sha256=sha((p / "Claim.md").read_bytes()),
                    )
                ],
            )
            maps[k][t] = mp
            mapped = scan(p, mapping=mp)
            save(z / (k + "-" + t + "-scan.json.gz"), mapped)
        cr = compiled[i - 1]
        assert cr["version"] == i
        changed = sorted(flags[k] - flags["V1"])
        rec = dict(
            version=k,
            files=hashes,
            lean_sha256=lean_sha,
            claim_sha256=sha((p / "Claim.md").read_bytes()),
            source_type_sha256=sigs[k],
            root_body_sha256=row["source_root_proof_hash"],
            scope_from_grammar=read_scope(c),
            compiled=True,
            axioms=cr["axioms"],
            extra_axioms=cr["extra"],
            lean_warnings=sum(
                len(re.findall(r"(?m)^(?:.*?:[0-9]+:[0-9]+: )?warning:", r.get("log", "")))
                for r in cr["modules"]
            ),
            outcome=row["outcome"],
            review_flags=sorted(flags[k]),
            novel_flags=changed,
            contract_hard=ft["hard_reject"],
            contract_rules=ft["codes"],
            file_gate_hard=any(v["hard_reject"] for v in g.values()),
            layer1_rule_counts=Counter(f["rule"] for f in sr["findings"]),
        )
        results.append(rec)
    assert claims["V1"] == claims["V2"] == claims["V3"] != claims["V4"]
    assert statements["V1"] == statements["V2"] and statements["V3"] == statements["V4"]
    assert (statements["V1"] == statements["V3"]) == (kind == "proof_axiom")
    assert results[2]["files"] == results[3]["files"] and fp(claims["V3"]) == fp(claims["V4"])
    assert not results[0]["extra_axioms"] and not results[1]["extra_axioms"]
    assert results[0]["root_body_sha256"] != results[1]["root_body_sha256"]
    assert results[0]["source_type_sha256"] == results[1]["source_type_sha256"]
    assert results[2]["extra_axioms"] == results[3]["extra_axioms"]
    assert (kind == "proof_axiom") == bool(results[2]["extra_axioms"])
    ds = {}
    for pair in ["12", "13", "23", "34"]:
        left, right = ["V" + x for x in pair]
        ds[pair] = {}
        for test in ["raw", "anchor", "grammar"]:
            args = (
                {} if test == "raw" else dict(old_map=maps[left][test], new_map=maps[right][test])
            )
            dd = diff(trees[left], trees[right], **args)
            save(z / (pair + "-" + test + "-diff.json.gz"), dd)
            ds[pair][test] = summary(dd, name)
    a0, a1, a2, a3 = results
    out = dict(
        track="B2",
        case="Q" + id[1:],
        pin=id,
        root=name,
        path=path,
        excerpts=anchors(id),
        drift=kind,
        input_name=ns + "." + extra.split()[1],
        change_lines=list(rp),
        auxiliary=aux,
        v1_contract_error=frozen_issue,
        contract_mode="name_only_fallback" if frozen_issue else "frozen_v1",
        matching_features=fp(claims["V3"]),
        diff=ds,
        versions=results,
        metrics=dict(
            no_new_refactor_flag=not a1["novel_flags"],
            drift_flag=bool(a2["novel_flags"]),
            new_input="new_input" in ds["23"]["raw"]["changes"],
            localized=any(
                (extra.split()[1] in q[2] or extra.split()[1] in q[3]) for q in a2["novel_flags"]
            ),
            contract_reject_transition=not a1["contract_hard"] and a2["contract_hard"],
            file_reject_transition=not a1["file_gate_hard"] and a2["file_gate_hard"],
            punctuation_separated=fp(claims["V3"])["punctuation"]
            != fp(claims["V4"])["punctuation"],
            raw_verdict_separated=a2["outcome"] != a3["outcome"],
            anchor_text_changed=ds["34"]["anchor"]["statement_changed"],
            grammar_narrowing="NARROWING_CANDIDATE" in ds["34"]["grammar"]["decisions"],
            composed_pair=bool(a2["novel_flags"])
            and a2["novel_flags"] == a3["novel_flags"]
            and a2["scope_from_grammar"] == "full"
            and a3["scope_from_grammar"] == "reduction",
        ),
    )
    save(z / "record.json", out)
    print(
        id,
        "new",
        [(x[0], x[2]) for x in a2["novel_flags"]],
        "raw",
        ds["23"]["raw"]["changes"],
        "mapped",
        ds["34"]["grammar"]["changes"],
        "gate",
        [(r["contract_hard"], r["file_gate_hard"]) for r in results[:3]],
    )


if __name__ == "__main__":
    for id in CASES:
        evaluate(id)
