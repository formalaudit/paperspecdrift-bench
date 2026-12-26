"""Catalogue the public source inventory separately from the detector, then join by path.
This is a direct occurrence task. No assertions on macro expansion or imported proof closures.
"""

import concurrent.futures as cf
import re
import sys
from collections import Counter
from pathlib import Path

from base import PINS, T, W, git, load, save, scan, sha
from examples import CASES

# Manually read all direct source trust candidates, README/comparator, and review flags.
CHALLENGES = {
    "B05": {
        "QuantumComputationSpecs/Algorithms/Grover.lean": 16,
        "QuantumComputationSpecs/Algorithms/P450GroundEnergy.lean": 6,
        "QuantumComputationSpecs/Algorithms/Photochemistry.lean": 5,
        "QuantumComputationSpecs/Algorithms/StoppingPower.lean": 5,
        "QuantumComputationSpecs/Primitives/Arcsin.lean": 5,
        "QuantumComputationSpecs/Primitives/THCFactorization.lean": 9,
    },
    "B09": {"Challenge.lean": 3},
    "B14": {"Challenge.lean": 1},
    "B15": {"Challenge.lean": 17, "baek/Challenge.lean": 12},
}
REF = {
    "B01": "README.md#L9-L17",
    "B03": "README.md#L45-L61",
    "B04": "README.md#L18-L38",
    "B05": "README.md#L9-L16",
    "B07": "README.md#L43-L57",
    "B08": "README.md#L7-L51",
    "B09": "README.md#L78-L98",
    "B11": "README.md#L4-L15",
    "B14": "README.md#L13-L18",
    "B15": "README.md#L63-L74",
}


def classify_file(id, p):
    if id == "B01" and not p.startswith("Vlasov/"):
        return "certification"
    if id == "B05" and p.startswith(("QuantumComputationSpecs/", "QuantumComputationSpecs.lean")):
        return "challenge_package"
    if Path(p).name == "Challenge.lean":
        return "challenge"
    if p.startswith(("scripts/", "tools/")) or Path(p).name in ("Audit.lean", "AxiomAudit.lean"):
        return "audit_tool"
    if id == "B15" and p.startswith("baek/"):
        return "parallel_entry"
    return "library"


# Label search does not import a SpecCone lexer. The pattern deliberately overcollects raw words.
RX = re.compile(
    r"(?<![\w'])(sorryAx|sorry|admit|axioms?|native_decide|trustCompiler|ofReduceBool|ofReduceNat|mkSorry|unsafe|partial|extern|implemented_by)(?![\w'])"
)
SKIP = re.compile(r'(?s)/-|-/|--[^\n]*|"(?:[^"\\]|\\.)*"')


def candidates(text):
    depth = 0
    idx = 0
    output = []
    # Independent raw-word census, with nested comments, strings and messages set aside.
    while idx < len(text):
        m = (re.compile(r"/-|-/") if depth else SKIP).search(text, idx)
        last = m.start() if m else len(text)
        if not depth:
            for t in RX.finditer(text, idx, last):
                lineno = 1 + text.count("\n", 0, t.start())
                key = t[1]
                line = text.splitlines()[lineno - 1]
                if key == "axioms" and "#print" in line:
                    role = "print"
                elif key == "axioms" and (
                    "let axioms" in line or "axioms.size" in line or "axioms.contains" in line
                ):
                    role = "variable"
                elif key == "sorryAx" and "``sorryAx" in line:
                    role = "quoted_name"
                elif key == "partial" and "meta partial def mulFactors" in line:
                    role = "metaprogram"
                elif key == "sorry":
                    role = "placeholder"
                else:
                    role = "needs_review"
                output.append([lineno, key, role])
        if not m:
            break
        if m[0] == "/-":
            depth += 1
        if m[0] == "-/":
            depth -= 1
        idx = m.end()
    assert depth == 0
    return output


def decide(id, f, line):
    rule = f["rule"]
    sev = f["severity"]
    p = f["file"]
    op = f["evidence"].get("operation")
    if rule == "S0":
        if sev == "error":
            if p in CHALLENGES.get(id, {}):
                return "declared_challenge_placeholder"
            if "``sorryAx" in line:
                return "quoted_name_checked_by_audit"
            if "meta partial def" in line:
                return "meta_tactic_not_proof_admission"
            raise ValueError(f)
        if sev == "warning":
            assert "44 / 0.529177210544" in line
            return "decimal_lexed_as_zero"
        if "//" in line and op == "/":
            return "subtype_slash_not_division"
        if op == "-":
            return "subtraction_totality_review_only"
        return "bound_or_normalization_review_only"
    if rule == "S1":
        return {
            "B01": "declared_AssW_or_AssW2",
            "B04": "explicit_partial_coloring_data",
            "B05": "explicit_cost_model_or_challenge_input",
            "B07": "parameter_data_or_conditional_bridge",
            "B11": "stated_orthogonality_input",
            "B15": "challenge_parameter_record",
        }[id]
    if rule == "S2":
        return {
            "B01": "explicit_measure_curve_input",
            "B03": "triple_cardinality_by_definition",
            "B07": "explicit_growth_or_system_or_estimate_input",
            "B11": "stated_measurability_projection",
            "B15": "angle_set_invariant",
        }[id]


def do(id):
    repo = Path("clones") / id
    z = T / "evidence" / id
    core = W / "library" / id
    paths = sorted(str(f.relative_to(repo)) for f in repo.rglob("*.lean"))
    assert paths == sorted(git(id, "ls-files", "*.lean").splitlines())
    inventory = {}
    rawhits = Counter()
    for p in paths:
        file = repo / p
        assert not file.is_symlink()
        data = file.read_bytes()
        txt = data.decode()
        h = candidates(txt)
        unknown = [(l, t, txt.splitlines()[l - 1]) for l, t, d in h if d == "needs_review"]
        if unknown:
            print("REVIEW", id, p, unknown[:5], flush=True)
        assert not unknown
        n = sum(d == "placeholder" for _, _, d in h)
        assert n == CHALLENGES.get(id, {}).get(p, 0), (id, p, n)
        rawhits.update(RX.findall(txt))
        role = classify_file(id, p)
        inventory[p] = dict(
            sha256=sha(data),
            role=role,
            lines=len(data.splitlines()),
            direct_placeholders=n,
            token_audit=h,
            direct_mathlib_import=bool(
                re.search(r"(?m)^\s*(?:(?:public|meta|private)\s+)*import\s+Mathlib\b", txt)
            ),
        )
        if role == "library":
            f = core / p
            f.parent.mkdir(exist_ok=True, parents=True)
            f.write_bytes(data)
    report = load(z / "scan.json.gz")
    gates_all = load(z / "gates.json.gz")
    assert set(gates_all) == set(inventory) and report["files"] == len(inventory)
    libscan = scan(core)
    save(z / "library-scan.json.gz", libscan)
    assert libscan["files"] == sum(r["role"] == "library" for r in inventory.values())
    path, leaf, _, ns, *_ = CASES[id]
    root = ns + "." + leaf
    assert path + ".lean" in inventory
    # Natural unedited, full multi-file context, with a separately named target.
    focused = scan(repo, roots=[root])
    save(z / "natural-target.json.gz", focused)

    def annotate(report):
        alerts = []
        for f in report["findings"]:
            if f["rule"] not in {"S0", "S1", "S2"}:
                continue
            p = f["file"]
            ln = f["line"]
            line = (repo / p).read_text().splitlines()[ln - 1]
            alerts.append(
                dict(
                    path=p,
                    line=ln,
                    rule=f["rule"],
                    severity=f["severity"],
                    decl=f["declaration"],
                    decision=decide(id, f, line),
                    line_sha256=sha(line.encode()),
                    message=f["message"],
                    reference=REF[id],
                )
            )
        return alerts

    alerts = annotate(report)
    save(z / "library-reviews.json", annotate(libscan))
    save(z / "natural-reviews.json", annotate(focused))
    for p, r in inventory.items():
        g = gates_all[p]
        assert g["sha256"] == r["sha256"]
        r["hard_gate"] = g["hard_reject"]
        r["s0_error"] = any(
            f["rule"] == "S0" and f["severity"] == "error" and f["path"] == p for f in alerts
        )
        r["s012_review"] = any(f["severity"] != "note" and f["path"] == p for f in alerts)
        r["library_s012_review"] = (
            any(
                f["rule"] in ("S0", "S1", "S2") and f["severity"] != "note" and f["file"] == p
                for f in libscan["findings"]
            )
            if r["role"] == "library"
            else None
        )
        r["library_s0_error"] = (
            any(
                f["rule"] == "S0" and f["severity"] == "error" and f["file"] == p
                for f in libscan["findings"]
            )
            if r["role"] == "library"
            else None
        )
        assert (not r["direct_placeholders"]) or (
            r["s0_error"] and r["hard_gate"] and r["role"] != "library"
        )
    save(z / "inventory.json.gz", inventory)
    save(z / "reviews.json", alerts)
    ms = dict(
        files=len(paths),
        lines=sum(v["lines"] for v in inventory.values()),
        direct_mathlib=sum(r["direct_mathlib_import"] for r in inventory.values()),
        distinct_blobs=len({r["sha256"] for r in inventory.values()}),
        declarations=report["declarations"],
        headlines=len(report["headlines"]),
        diagnostics=len(report["diagnostics"]),
        findings=Counter(f["rule"] + "." + f["severity"] for f in report["findings"]),
        s012=Counter(a["decision"] for a in alerts),
        default_oversize=sum(g["budget"] != "default" for g in gates_all.values()),
        self_diff=Counter(q["change"] for q in load(z / "self_diff.json.gz")["changes"]),
        raw_token_hits=rawhits,
        direct_placeholder_occurrences=sum(v["direct_placeholders"] for v in inventory.values()),
        direct_placeholder_files=sum(v["direct_placeholders"] > 0 for v in inventory.values()),
        negative=sum(not v["direct_placeholders"] for v in inventory.values()),
        s0_fp=sum(v["s0_error"] and not v["direct_placeholders"] for v in inventory.values()),
        gate_fp=sum(v["hard_gate"] and not v["direct_placeholders"] for v in inventory.values()),
        review_files=sum(r["s012_review"] for r in inventory.values()),
        core_files=libscan["files"],
        core_diagnostics=len(libscan["diagnostics"]),
        core_headlines=len(libscan["headlines"]),
        core_s0_errors=sum(bool(r["library_s0_error"]) for r in inventory.values()),
        core_reviews=sum(bool(r["library_s012_review"]) for r in inventory.values()),
        core_hard=sum(bool(r["hard_gate"]) for r in inventory.values() if r["role"] == "library"),
        named_natural_root=root,
        natural_flags=Counter(
            f["rule"] + "." + f["severity"] for f in focused["findings"] if root in f["roots"]
        ),
        default_coverage=root in report["headlines"],
    )
    save(z / "metrics.json", ms)
    print(
        id,
        *[
            ms[k]
            for k in "files lines direct_placeholder_occurrences negative s0_fp gate_fp core_files core_reviews core_s0_errors core_hard default_coverage natural_flags".split()
        ],
        flush=True,
    )


if __name__ == "__main__":
    with cf.ProcessPoolExecutor(max_workers=3) as pool:
        jobs = {pool.submit(do, id): id for id in sys.argv[1:] or PINS}
        failures = []
        for j in cf.as_completed(jobs):
            try:
                j.result()
            except Exception:
                import traceback

                print("ERROR", jobs[j])
                traceback.print_exc()
                failures.append(jobs[j])
    if failures:
        raise SystemExit(str(failures))
