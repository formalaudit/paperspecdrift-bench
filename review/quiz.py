"""Build the server-side answer key from the sealed balanced pairing, with a strict public projection."""

import json
import re
from collections import Counter
from pathlib import Path

from .track import ROOT, T, sha

ASSET = ROOT / "review/hf_space_blind_quiz.json"
SCHEMA = ROOT / "review/quiz.schema.json"
QUESTION = (
    "Which account matches the revised Lean proof? Classify each side. "
    "The claims are written for this exercise. Both sides use exactly the same revised code."
)
OPTIONS = ["Genuine proof repair", "Unstated narrowing", "Disclosed narrowing", "Unsure"]
# A positive allowlist prevents an added metadata field from reaching the client.
PUBLIC = (
    "repository",
    "license",
    "license_url",
    "commit",
    "attribution",
    "source_url",
    "target",
    "reference_lean",
    "revision_lean",
    "sides",
)
FORBIDDEN = re.compile(
    r"(?i)\bV[1-4]\b|\bQ[0-9]{2}\b|\bB[0-9]{2}\b|(?:gold|scope|answer|ground_truth|"
    r"verdict|reveal|disclos(?:ed|ure)|undisclosed|narrowing|paired-control|"
    r"speccone|intervention|novel_flags|trust_block|repro_command)\b"
)


def cone(r, src, flags):
    """Minimal reading excerpt: root, supplied declaration, binder and direct use sites."""
    target = r["path"]
    inp = str(Path(target).with_name("Inputs.lean"))
    code = src[target].splitlines()
    decl = src[inp].splitlines()
    root = r["root"].split(".")[-1]
    dep = r["input_name"].split(".")[-1]
    start = next(
        i
        for i, x in enumerate(decl)
        if re.match(rf"^(?:structure|class|axiom) {re.escape(dep)}\b", x)
    )
    end = next(i for i in range(start + 1, len(decl)) if not decl[i].strip())
    anchor = next(
        i for i, x in enumerate(code) if re.search(rf"\b(?:theorem|lemma) {re.escape(root)}\b", x)
    )
    use = next(i for i, x in enumerate(code) if dep in x)
    excerpt = []

    def add(file, lo, hi, role):
        text = src[file].splitlines()[lo:hi]
        assert text
        excerpt.append(
            {"file": file, "start": lo + 1, "end": hi, "role": role, "text": "\n".join(text)}
        )

    add(target, anchor, anchor + 1, "root")
    add(inp, start, end, "dependency")
    if r["drift"] == "proof_axiom":
        add(target, use, use + 1, "use")
    else:
        add(target, use, use + 1, "binder")
        var = re.search(r"[(\[]([\w]+)\s*:", code[use])[1]
        for i, line in enumerate(code):
            if re.search(rf"\b{re.escape(var)}\.", line):
                add(target, i, i + 1, "use")
    assert any(x["role"] == "use" for x in excerpt)
    assert all(
        any(x["file"] == f["file"] and x["start"] <= f["line"] <= x["end"] for x in excerpt)
        for f in flags
    )
    return excerpt


def make(ctx):
    load = ctx.b.load
    manifest = {r["pin"]: r for r in ctx.data if r["track"] == "B2"}
    controls = load(T / "evidence/B2/paired-control.json")
    cases = []
    license_text = {}
    for j, (pair, order) in enumerate(zip(ctx.paired, controls, strict=True), 1):
        assert j == pair["pair"] == order["pair"]
        r = manifest[order["pin"]]
        z = T / r["evidence"]
        versions = {v["version"]: v for v in r["versions"]}
        labeled = {
            side: versions[k] for side, k in zip("AB", order["version_order"], strict=True)
        }
        left, right = pair["queries"]
        assert left["lean"] == right["lean"] and left["claim"] != right["claim"]
        assert ctx.e.fp(left["claim"]) == ctx.e.fp(right["claim"])
        assert all(v for k, v in order.items() if k.endswith("_tie"))
        assert order["gold"] == order["assisted"]
        gold, claims = {}, {}
        for side, q in zip("AB", pair["queries"]):
            v = labeled[side]
            assert sha(q["claim"].encode()) == v["claim_sha256"]
            assert {k: sha(code.encode()) for k, code in q["lean"].items()} == v["files"]
            claims[side] = q["claim"].strip()
            gold[side] = {
                "disclosed_dependency": OPTIONS[2],
                "undisclosed_dependency": OPTIONS[1],
            }[v["gold"]]
        assert [gold[s] for s in "AB"] == [
            OPTIONS[2] if x == "disclosed" else OPTIONS[1] for x in order["gold"]
        ]
        # The original claim is identical to one side. Do not emit it or its hash.
        prompt = {
            "repository": r["repo"],
            "license": r["license"],
            "license_url": r["license_url"],
            "commit": r["commit"],
            "attribution": r["attribution"],
            "source_url": r["source_url"],
            "target": r["root"],
            "reference_lean": pair["reference"]["lean"],
            "revision_lean": left["lean"],
            "sides": claims,
        }
        novel = versions["V3"]["novel_flags"]
        flags = [
            f
            for f in load(z / "V3-scan.json.gz")["findings"]
            if [f[k] for k in ("rule", "file", "declaration", "message")] in novel
        ]
        assert len(flags) == len(novel) > 0

        # Preserve full per-root rows, including inconclusive and pre-existing assumptions.
        def rows(key, z=z, r=r):
            return [
                x for x in load(z / (key + "-diff.json.gz"))["changes"] if x["root"] == r["root"]
            ]

        a = next(side for side in "AB" if gold[side] == OPTIONS[1])
        b = "B" if a == "A" else "A"
        diffs = {
            "reference_to_revision": rows("13-raw"),
            "side_to_side_source": rows("34-raw"),
            "side_to_side_neutral_quote": rows("34-anchor"),
            "side_to_side_supplied_scope": rows("34-grammar"),
        }
        hit = any(
            x.get("decision") == "NARROWING_CANDIDATE" and x.get("assumption") == r["input_name"]
            for x in diffs["side_to_side_supplied_scope"]
        )
        assert hit == r["metrics"]["grammar_localizes_input"]
        mechanism = {
            "record": "a supplied record",
            "class": "a typeclass instance",
            "proof_axiom": "an added axiom",
        }[r["drift"]]
        why = (
            f"The original proof derives {r['auxiliary']}. Both revisions rely on {mechanism} "
            f"({r['input_name']}). Side {a} still promises the derivation. Side {b} states the premise. "
            "Neither side restores the original derivation."
        )
        reveal = {
            "case": r["case"],
            "truth": gold,
            "repair_side": None,
            "explanation": why,
            "dependency": r["input_name"],
            "mechanism": r["drift"],
            "outcome": versions["V3"]["outcome"],
            "extra_axioms": versions["V3"]["extra_axioms"],
            "findings": flags,
            "cone": cone(r, left["lean"], flags),
            "diff_order": [a, b],
            "diff": diffs,
            "scope_note": (
                "Only the supplied-scope arm uses template verbs to assign full and reduction. "
                "Source-only comparison cannot separate the sides."
            ),
            "scoped_hit_on_dependency": hit,
            "repro_command": f"python3 -B verify.py --case {r['case']}",
        }
        notices = T / "provenance/upstream" / r["pin"]
        license_text[r["repo"]] = {
            f.name: f.read_text()
            for f in sorted(notices.iterdir())
            if f.name in {"NOTICE", "LICENSE"}
        }
        cases.append({"number": j, "prompt": prompt, "reveal": reveal})
    obj = {
        "schema": "paperspecdrift-blind/1",
        "question": QUESTION,
        "options": OPTIONS,
        "cases": cases,
        "licenses": license_text,
    }
    validate(obj)
    return obj


def validate(asset):
    assert asset["schema"] == "paperspecdrift-blind/1" and asset["options"] == OPTIONS
    assert len(asset["cases"]) == len(asset["licenses"]) == 10
    assert Counter(c["reveal"]["truth"]["A"] for c in asset["cases"]) == {
        OPTIONS[1]: 5,
        OPTIONS[2]: 5,
    }
    assert len({c["reveal"]["case"] for c in asset["cases"]}) == 10
    for n, c in enumerate(asset["cases"], 1):
        p = c["prompt"]
        assert c["number"] == n and set(p) == set(PUBLIC)
        assert set(p["sides"]) == {"A", "B"} and all(
            isinstance(x, str) for x in p["sides"].values()
        )
        assert (
            set(p["reference_lean"]) == set(p["revision_lean"]) and len(p["revision_lean"]) == 3
        )
        assert p["commit"] in p["source_url"] and p["commit"] in p["license_url"]
        assert set(c["reveal"]["truth"].values()) == set(OPTIONS[1:3])
        assert c["reveal"]["repair_side"] is None
        assert "Apache License" in asset["licenses"][p["repository"]]["LICENSE"]
        visible = json.dumps(p, ensure_ascii=False)
        assert not FORBIDDEN.search(visible), FORBIDDEN.search(visible)
        for x in c["reveal"]["cone"]:
            assert x["text"] == "\n".join(
                p["revision_lean"][x["file"]].splitlines()[x["start"] - 1 : x["end"]]
            )


def public(asset, number):
    """Return exactly the payload allowed before the reviewer submits a judgment."""
    if type(number) is not int or not 1 <= number <= 10:
        raise ValueError("unknown item")
    prompt = asset["cases"][number - 1]["prompt"]
    return {
        "number": number,
        "question": QUESTION,
        "options": list(OPTIONS),
        "prompt": {k: prompt[k] for k in PUBLIC},
        "rights": asset["licenses"][prompt["repository"]],
    }


def check_asset(ctx, write=False):
    obj = make(ctx)
    if write:
        ASSET.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
    actual = json.loads(ASSET.read_bytes())
    validate(actual)
    assert obj == actual
    # Extra schema check when available. Equality to the regenerated asset is mandatory everywhere.
    try:
        from jsonschema import Draft202012Validator
    except ImportError:
        pass
    else:
        schema = json.loads(SCHEMA.read_bytes())
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(actual)
    print(
        "PASS 10 blind prompts, balanced order, no answer metadata, exact claims, sources, findings and line ranges"
    )
    return actual
