"""Generate multi-module theorem slices. No external build scripts, symlinks or implicit dependencies."""

import concurrent.futures as cf
import os
import re
import shutil
import subprocess as sp
import sys
import textwrap
from collections import Counter
from pathlib import Path

from base import PINS, R, T, W, save, sha
from examples import CASES

B = T / "B2"


def excerpt(id, path, a, b):
    return "".join(
        (R / "clones" / id / (path + ".lean")).read_bytes().decode().splitlines(True)[a - 1 : b]
    )


def anchors(id):
    path, n, imports, ns, opens, defs, rng, *_ = CASES[id]
    return [
        dict(file=q + ".lean", lines=[a, b], sha256=sha(excerpt(id, q, a, b).encode()))
        for q, a, b in [(path, *rng), *[(path, *v) if len(v) == 2 else v for v in defs]]
    ]


def generate(id):
    (
        path,
        n,
        imports,
        ns,
        opens,
        defs,
        rng,
        mechanism,
        extra,
        binder,
        remove,
        replacement,
        thm,
        aux,
        verbs,
    ) = CASES[id]
    a, b = rng
    x, y = remove
    name = ns + "." + n
    prefix = path.rsplit("/", 1)[0]
    src = excerpt(id, path, a, b)
    assert src.count(":= by") >= 1 and src.endswith("\n")
    sig, body = src.split(":= by", 1)
    assert sig.rstrip().split("\n")[-1].strip()
    changed = excerpt(id, path, a, x - 1) + replacement + "\n" + excerpt(id, path, y + 1, b)
    if binder:
        s = changed.index(" :\n")
        changed = changed[:s] + "\n    " + binder + changed[s:]
    alt = sig + ":= by\n  exact (by" + textwrap.indent(body, "  ") + "  )\n"
    hdr = excerpt(id, path, 1, {"B01": 5, "B04": 4, "B05": 15, "B11": 5, "B14": 5}.get(id, 0))
    assert not hdr or "-/" in hdr
    notice = (
        hdr
        + "-- Local benchmark adaptation of "
        + PINS[id]["repo"]
        + " at "
        + PINS[id]["commit"]
        + ".\n-- Selected declarations and imports. See LICENSE and source attribution.\n"
    )
    decls = "\n".join(excerpt(id, path, *v) if len(v) == 2 else excerpt(id, *v) for v in defs)
    context = "".join("import Mathlib." + mod + "\n" for mod in imports.split())
    if id == "B05":
        decls = decls + "\nend PowerLawCost\n"
    if id == "B03":
        context += "\n-- Legacy spelling in the source, with its Mathlib 4.35 proof.\n"
        context += "universe uCompat\nopen Cardinal in\ntheorem Ordinal.iSup_lt {α : Type uCompat} {f : α → Cardinal.{uCompat}} {a : Cardinal.{uCompat}}\n    (ha : #α < a.ord.cof) (hf : ∀ i, f i < a) : ⨆ i, f i < a :=\n  Cardinal.iSup_lt_of_lt_cof_ord ha hf\n"
    pre = "noncomputable section\n" + opens + "\n"
    if id == "B04":
        pre = pre.replace(" [DecidableEq V]", "")  # upstream omit
    context = (
        notice
        + context
        + "\n"
        + pre
        + "namespace "
        + ("ResourceCounting" if id == "B05" else ns)
        + "\n\n"
        + decls
        + "\nend "
        + ("ResourceCounting" if id == "B05" else ns)
        + "\n"
    )
    stem = prefix.replace("/", ".")
    main = notice + "import " + stem + ".Inputs\n\n" + pre + "namespace " + ns + "\n\n"
    inputFile = notice + "import " + stem + ".Context\n\n" + pre + "namespace " + ns + "\n\n"
    for k in range(1, 5):
        p = B / id / ("V" + str(k))
        (p / prefix).mkdir(parents=True, exist_ok=True)
        for fn in ["LICENSE", "NOTICE"]:
            origin = R / "clones" / id / fn
            if origin.is_file():
                shutil.copyfile(origin, p / fn)
        (p / "lean-toolchain").write_text("leanprover/lean4:v4.35.0\n")
        (p / prefix / "Context.lean").write_text(context)
        (p / prefix / "Inputs.lean").write_text(
            inputFile + (extra if k > 2 else "") + "\n\nend " + ns + "\n"
        )
        (p / (path + ".lean")).write_text(
            main + [src, alt, changed, changed][k - 1] + "\nend " + ns + "\n"
        )
        u, v = verbs.split()
        if k == 4:
            u, v = v, u
        claim = f"{thm}. We {u} {aux}, which one could also {v} separately."
        (p / "Claim.md").write_text(claim + "\n")

    def leanBytes(k):
        p = B / id / ("V" + k)
        return {str(q.relative_to(p)): q.read_bytes() for q in p.rglob("*.lean")}

    c, d = [(B / id / k / "Claim.md").read_text() for k in ["V3", "V4"]]
    assert re.sub("[a-zA-Z]", "_", c) == re.sub("[a-zA-Z]", "_", d)
    assert Counter(c.split()) == Counter(d.split())
    assert leanBytes("3") == leanBytes("4") and leanBytes("1") != leanBytes("2") != leanBytes("3")
    assert all("sorry" not in ln.decode() for v in "1234" for ln in leanBytes(v).values())
    return name


def build(id):
    name = generate(id)
    path = CASES[id][0]
    prefix = path.rsplit("/", 1)[0]
    lean = W / "lean35/bin/lean"
    if not lean.exists():
        lean = Path(shutil.which("lean"))
    assert "eb6cafb7290e8bd5f2937522d8d804f58f02bafc" in sp.check_output(
        [str(lean), "--version"], text=True
    )
    cache = W / "cache35/.lake"
    lp = (
        (
            [str(cache / "build/lib/lean")]
            + list(map(str, sorted((cache / "packages").glob("*/.lake/build/lib/lean"))))
        )
        if cache.exists()
        else [os.environ["LEAN_PATH"]]
    )
    out = T / "evidence" / "B2" / id
    out.mkdir(exist_ok=True, parents=True)
    results = []
    for k in range(1, 5):
        p = B / id / ("V" + str(k))
        d = W / "build" / id / ("V" + str(k))
        (d / prefix).mkdir(parents=True, exist_ok=True)
        env = dict(os.environ, LEAN_PATH=os.pathsep.join([str(d), *lp]), LEAN_NUM_THREADS="2")
        summary = []
        for m in ["Context", "Inputs", path.split("/")[-1]]:
            rel = prefix + "/" + m + ".lean"
            output = d / (prefix + "/" + m + ".olean")
            if m == "Context" and k > 1 or m == "Inputs" and k in [2, 4]:
                ref = "V1" if m == "Context" or k == 2 else "V3"
                assert (p / rel).read_bytes() == (p.parent / ref / rel).read_bytes()
                srcdir = d.parent / ref / prefix
                for a in srcdir.glob(m + ".*"):
                    if a.suffix != ".lean":
                        shutil.copyfile(a, output.parent / a.name)
                summary.append(dict(module=rel, identical_to=ref))
                continue
            if m in ["Context", "Inputs"]:
                args = [str(lean), "-o", str(output), rel]
                stdin = None
            else:
                # Feed the exact file with only two observations appended. Never put them into the scan.
                stdin = (
                    (p / rel).read_text() + "\n#check @" + name + "\n#print axioms " + name + "\n"
                )
                args = [str(lean), "--stdin"]
            res = sp.run(
                args,
                env=env,
                input=stdin,
                cwd=p,
                text=True,
                stdout=sp.PIPE,
                stderr=sp.STDOUT,
                timeout=150,
            )
            summary.append(
                dict(module=rel, exit=res.returncode, log=res.stdout.replace(str(R), "$LANE"))
            )
            if res.returncode:
                (W / (id + "-error.log")).write_text(res.stdout)
                print("ERROR", id, k, m, res.stdout[:550], flush=True)
                return False
        axioms = re.search(r"depends on axioms: \[([^\]]*)\]", res.stdout, re.S)
        assert axioms or "does not depend on any axioms" in res.stdout, (name, res.stdout[:250])
        axs = sorted(w.strip() for w in axioms[1].split(",")) if axioms else []
        other = set(axs) - {"propext", "Classical.choice", "Quot.sound"}
        expected = (
            {CASES[id][3] + "." + CASES[id][8].split()[1]}
            if CASES[id][7] == "proof_axiom" and k > 2
            else set()
        )
        assert other == expected, (other, expected)
        results.append(dict(version=k, modules=summary, axioms=axs, extra=sorted(other)))
        print(id, k, axs, flush=True)
    save(out / "lean.json", results)
    return True


if __name__ == "__main__":
    with cf.ProcessPoolExecutor(max_workers=3) as pool:
        jobs = {pool.submit(build, id): id for id in sys.argv[1:] or CASES}
        errors = []
        for j in cf.as_completed(jobs):
            try:
                if not j.result():
                    errors.append(jobs[j])
            except Exception:
                import traceback

                print("ERROR", jobs[j])
                traceback.print_exc()
                errors.append(jobs[j])
    if errors:
        raise SystemExit("Failed: " + str(errors))
