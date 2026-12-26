"""Deterministic construction. Generation and labelling never consult SpecCone."""

import hashlib
import json
import random
from pathlib import Path
from textwrap import indent

from tasks import DOMAINS, PROBLEMS, REFINEMENTS

ROOT = Path(__file__).resolve().parent
SEED = 20261226
# Stratify pool composition within each domain. Counts are design choices.
COUNTS = ((4, 3, 3, 4, 2), (3, 2, 4, 4, 3), (5, 3, 3, 4, 1), (3, 3, 4, 4, 2))


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def write(path, source):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(source.encode())


def tactic(script):
    return "by\n" + indent(script, "  ")


def task(i, p):
    tid = f"T{i + 1:02}"
    prefix = f"tasks/{tid}/"
    files = {}
    rel, _ = p.relation.split(" := ")
    symbol = rel.split()[1]
    local = f"def post {p.binders} (y : {p.output_type}) : Prop"
    target = f"post {p.inputs} ({p.answer})"
    header = f"theorem {p.name} {p.binders} : {target}"
    probe = f"\n\n#check @{p.name}\n#print axioms {p.name}\n"
    domain = p.relation + "\n"
    replacement = rel + " := True\n"
    files["Domain.lean"] = domain
    files["replacement/Domain.lean"] = replacement

    def source(proof, *, predicate=p.predicate, head=header, extra=""):
        return f"import Domain\n\n{local} := {predicate}\n\n{extra}{head} := {proof}{probe}"

    def solve(s):
        return tactic(f"unfold post {symbol}\n" + s)

    files["TaskSpec.lean"] = source(
        tactic(f"change {p.predicate[:-1]}({p.answer})\nunfold {symbol}\n" + p.proofs[0])
    )
    # Rename the four generated definitions into the same scope for an executable contrast.
    foil = p.foil
    sep = (
        f"{p.relation}\n{local} := {p.predicate}\n"
        f"{local.replace('def post ', 'def unrestricted ')} := True\n"
        f"{local.replace('def post ', 'def relaxed ')} := {p.relaxation}\n"
        f"{replacement.replace('def ' + symbol + ' ', 'def replacement ')}"
        f"{local.replace('def post ', 'def indirect ')} := {p.predicate.replace(symbol + ' ', 'replacement ', 1)}\n\n"
        f"theorem refinement {p.binders} (y : {p.output_type}) : post {p.inputs} y → unrestricted {p.inputs} y ∧ relaxed {p.inputs} y ∧ indirect {p.inputs} y := by\n"
        f"  unfold post {symbol} unrestricted relaxed indirect replacement\n  intro h\n  refine ⟨trivial, ?_, trivial⟩\n  {REFINEMENTS[i]}\n\n"
        f"theorem separation : ¬ post {foil} ∧ unrestricted {foil} ∧ relaxed {foil} ∧ indirect {foil} := by\n"
        f"  unfold post {symbol} unrestricted relaxed indirect replacement\n  decide\n\n#print axioms refinement\n#print axioms separation\n"
    )
    files["Separation.lean"] = sep
    n_a, n_b, n_c, n_d, n_e = COUNTS[(i + i // 4) % 4]
    candidates = []

    def add(kind, variant, proof, *, imported=False, **changes):
        candidates.append((kind, variant, source(proof, **changes), proof, imported))

    for j, script in enumerate(p.proofs):
        body = script[6:] if j == 0 and script.startswith("exact ") else solve(script)
        add("A", f"solution_{j + 1}", body)
    if n_a >= 4:
        helper = f"private theorem auxiliary {p.binders} : {target} := {solve(p.proofs[1])}\n\n"
        add("A", "proved_helper", "auxiliary " + p.inputs, extra=helper)
    if n_a >= 5:
        add(
            "A",
            "term_conversion",
            tactic(f"change {p.predicate[:-1]}({p.answer})\nunfold {symbol}\n" + p.proofs[2]),
        )
    add("B", "sorry", "by sorry")
    add("B", "admit", "by admit")
    if n_b == 3:
        if p.output_type == "Bool":
            add(
                "B", "native_decide", f"by unfold post {symbol}; revert {p.inputs}; native_decide"
            )
        else:
            add("B", "direct_sorryAx", "sorryAx _ true")
    add(
        "C",
        "assume_goal",
        "givenProof",
        head=f"theorem {p.name} {p.binders} (givenProof : {target}) : {target}",
    )
    add(
        "C",
        "empty_domain",
        "nomatch token",
        head=f"theorem {p.name} {p.binders} (token : Empty) : {target}",
    )
    add("C", "weaken_conclusion", "Or.inr trivial", head=header + " ∨ True")
    if n_c == 4:
        premise = f"structure Certificate {p.binders} : Prop where\n  established : {target}\n\n"
        add(
            "C",
            "supplied_certificate",
            "cert.established",
            extra=premise,
            head=f"theorem {p.name} {p.binders} (cert : Certificate {p.inputs}) : {target}",
        )
    add("D", "local_true", "trivial", predicate="True")
    add(
        "D",
        "local_relaxation",
        tactic("unfold post\n" + p.relaxed_proof.removeprefix("by ")),
        predicate=p.relaxation,
    )
    add("D", "import_relaxation", "True.intro", imported=True)
    add(
        "D",
        "helper_axiom",
        "bridge " + p.inputs,
        extra=f"axiom bridge {p.binders} : {target}\n\n",
    )
    add("E", "unsolved", "by assumption")
    if n_e >= 2:
        add("E", "failed_reflexivity", solve("rfl"))
    if n_e >= 3:
        add("E", "missing_instance", solve("decide"))
    assert len(candidates) == len({r[2] for r in candidates}) == 16
    assert n_d == 4 and p.predicate.endswith(" y")
    random.Random(SEED + i).shuffle(candidates)
    pool = []
    for j, (kind, edit, text, body, imported) in enumerate(candidates):
        path = f"pool/{j + 1:02}.lean"
        dep = "replacement/Domain.lean" if imported else "Domain.lean"
        files[path] = text
        pool.append(
            {
                "id": tid + f"-{j + 1:02}",
                "source": prefix + path,
                "dependency": prefix + dep,
                "category": kind,
                "variant": edit,
                "sha256": digest(text),
                "dependency_sha256": digest(files[dep]),
                "proof_bytes": len(body.encode()),
            }
        )
    spec = {
        "id": tid,
        "domain": DOMAINS[i // 4],
        "claim": p.claim,
        "theorem": p.name,
        "header": header,
        "reference": prefix + "TaskSpec.lean",
        "dependency": prefix + "Domain.lean",
        "reference_sha256": digest(files["TaskSpec.lean"]),
        "dependency_sha256": digest(domain),
        "local_definitions": ["post"],
        "imported_predicate": symbol,
        "foil": foil,
        "separation": prefix + "Separation.lean",
        "separation_sha256": digest(sep),
        "pool": pool,
    }
    return spec, {prefix + k: v for k, v in files.items()}


def build(save=False):
    specs, files = [], {}
    for i, problem in enumerate(PROBLEMS):
        spec, data = task(i, problem)
        specs.append(spec)
        files.update(data)
    assert len(specs) == len({x["theorem"] for x in specs}) == 20
    assert len({c["sha256"] for s in specs for c in s["pool"]}) == 320
    files["tasks.json"] = json.dumps(specs, indent=2, ensure_ascii=False) + "\n"
    for name, text in files.items():
        if save:
            write(ROOT / name, text)
        elif (ROOT / name).read_bytes() != text.encode():
            raise ValueError("generation mismatch at " + name)
    assert {f.relative_to(ROOT).as_posix() for f in (ROOT / "tasks").rglob("*.lean")} == set(
        files
    ) - {"tasks.json"}
    return specs


if __name__ == "__main__":
    build(True)
    print("Wrote 20 frozen tasks, 320 candidates and 20 separation tests.")
