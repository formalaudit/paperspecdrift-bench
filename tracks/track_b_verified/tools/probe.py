"""Out-of-benchmark diagnostic control. Run after quartets.py. No corpus edits."""

import os
import subprocess as sp

from base import FrozenContract, T, W, save, score, sha
from examples import CASES

id = "B03"
name = "Erdos593.small_union"
path = CASES[id][0] + ".lean"
lean = W / "lean35/bin/lean"
cache = W / "cache35/.lake"
lp = (
    (
        [str(cache / "build/lib/lean")]
        + list(map(str, sorted((cache / "packages").glob("*/.lake/build/lib/lean"))))
    )
    if cache.exists()
    else [os.environ["LEAN_PATH"]]
)
out = {}
for v in ("V1", "V3"):
    p = T / "B2" / id / v
    inp = (p / path).read_text()
    assert inp.count("#") == 3
    for mode, replaces in dict(
        original=[], conclusion=["#(↥"], binder=["#ι", "#(X"], both=["#(↥", "#ι", "#(X"]
    ).items():
        src = inp
        for token in replaces:
            src = src.replace(token, "Cardinal.mk " + token[1:])
        try:
            c = FrozenContract.from_reference(src, name)
            status = "ok"
        except ValueError as err:
            status = str(err)
        if v == "V1" and mode == "both":
            ref = c
        r = dict(replacements=replaces, freeze=status, sha256=sha(src.encode()))
        if mode == "both":
            g = score(
                src,
                ref,
                {
                    str(q.relative_to(p)): q.read_text()
                    for q in p.rglob("*.lean")
                    if str(q.relative_to(p)) != path
                },
            )
            d = W / "build" / id / v
            chk = sp.run(
                [str(lean) if lean.exists() else "lean", "--stdin"],
                input=src + "\n#check @" + name + "\n#print axioms " + name + "\n",
                cwd=p,
                env=dict(
                    os.environ, LEAN_PATH=os.pathsep.join([str(d), *lp]), LEAN_NUM_THREADS="2"
                ),
                capture_output=True,
                text=True,
                timeout=100,
            )
            assert chk.returncode == 0, chk.stdout
            assert "sorryAx" not in chk.stdout
            r.update(lean_exit=chk.returncode, lean_log=chk.stdout, gate=g)
        out[v + "_" + mode] = r
        print(v, mode, status, r.get("gate", {}).get("hard_reject"))
save(T / "evidence/B2/B03/cardinality-control.json", out)
