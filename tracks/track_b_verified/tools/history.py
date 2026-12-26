"""Pin actual public first-parent transitions. Every Lean file is restored from git blobs."""

import concurrent.futures as cf
import re
import subprocess as sp
import sys
from pathlib import Path

from base import FrozenContract, T, W, compare, gates, git, load, save, scan, score, sha
from speccone.parser import parse_source

SAMPLES = [
    (
        "B01",
        "50489d7",
        "Vlasov/Vlasov/OT/Wasserstein",
        "Vlasov.wasserstein1_eq_zero_iff_measure_eq",
        "hypotheses_removed",
        "删除 μ、ν 的一阶矩可积假设，保留零距离等价结论。",
    ),
    (
        "B01",
        "7fbf531",
        "Vlasov/Vlasov/OT/WeakToLagrangian",
        "Vlasov.weak_isLagrangianVlasovSolutionOn",
        "disclosure_narrowed",
        "摘要把弱解的叠加原理限定在短时间窗，原定理已有 LocalSmallness_PL_buffer。",
    ),
    (
        "B14",
        "02c60e2",
        "Lovasz/Haxell",
        "Lovasz.haxell",
        "stub_and_generalization",
        "匹配构造替换占位，Fintype 与两项 DecidableEq 改为 Finite，证明内选取枚举。",
    ),
    (
        "B14",
        "ea8ce3c",
        "Lovasz/MutualNominations",
        "Lovasz.mutual_nominations",
        "stub_filled",
        "补入相互提名的概率估计。",
    ),
    (
        "B14",
        "4c34f1e",
        "Lovasz/Connecting/LabelSampling",
        "Lovasz.Connector.label_sampling",
        "stub_filled",
        "补入标签抽样论证。",
    ),
    (
        "B14",
        "d1a0c2b",
        "Lovasz/Absorption/InitialPartition",
        "Lovasz.LocalAbsorption.initial_partition",
        "stub_filled",
        "初始分割步骤由若干抽样引理组合完成。",
    ),
    (
        "B15",
        "70cf6a2",
        "MovingSofaStability/CapCoercivity",
        "MovingSofaStability.tangent_arcSquare_eq_energy",
        "stub_filled",
        "目标证明替换直接占位，依赖中仍有当时尚未完成的平移引理。参见 F11。",
    ),
    (
        "B15",
        "7a3a966",
        "MovingSofaStability/FloorCoverage",
        "MovingSofaStability.compact_floor_witnesses",
        "stub_filled",
        "用有向覆盖与紧性得到统一的正裕量。",
    ),
    (
        "B15",
        "bce1312",
        "MovingSofaStability/ConvexParallelArea",
        "MovingSofaStability.area_homotheticBody",
        "stub_filled",
        "用平面维数和体积缩放律证明位似体面积公式。",
    ),
    (
        "B15",
        "4662056",
        "MovingSofaStability/SharpReconstruction",
        "MovingSofaStability.sharp_middle_formula",
        "stub_and_section_include",
        "中段重建公式补入分段积分证明。声明前新增 include hφ h in，导出类型多出区间条件与 FourResidualData。",
    ),
    (
        "B15",
        "0594f7f",
        "MovingSofaStability/Residuals",
        "MovingSofaStability.tangentResidual_translation",
        "stub_filled",
        "补入三角恒等式证明。F07 的目标文件在本对中逐字节不变，其传递依赖随之改变。",
    ),
]


def snapshot(id, rev, p):
    files = git(id, "ls-tree", "-r", "--name-only", rev).splitlines()
    assert "LICENSE" in files
    for name in files:
        if not (
            name.endswith(".lean")
            or Path(name).name
            in (
                "LICENSE",
                "NOTICE",
                "lean-toolchain",
                "lake-manifest.json",
                "lakefile.toml",
                "PAPER.tex",
            )
        ):
            continue
        assert not Path(name).is_absolute() and ".." not in Path(name).parts
        b = sp.check_output(["git", "-C", "clones/" + id, "cat-file", "blob", rev + ":" + name])
        f = p / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(b)
    assert (
        b"Apache License" in (p / "LICENSE").read_bytes()
        and b"Version 2.0" in (p / "LICENSE").read_bytes()
    )


def target(a, root):
    r = a["ledger"]["rows"]
    return next(x for x in r if x["root_name"] == root)


def mk(i):
    id, prefix, stub, n, kind, explanation = SAMPLES[i]
    case = "F%02d" % (i + 1)
    after = git(id, "rev-parse", prefix + "^{commit}")
    before = git(id, "rev-parse", prefix + "^1")
    assert git(id, "show", "-s", "--format=%P", after).split()[0] == before
    path = stub + ".lean"
    z = T / "evidence" / "B1" / case
    record = dict(
        case=case,
        track="B1",
        pin=id,
        root=n,
        kind=kind,
        path=path,
        author=git(id, "log", "-1", "--format=%an", after),
        subject=git(id, "log", "-1", "--format=%s", after),
        observation_zh=explanation,
    )
    focused = []
    sig = []
    for j, rev in enumerate([before, after]):
        k = ("parent", "child")[j]
        p = W / "history" / case / k
        snapshot(id, rev, p)
        code = (p / path).read_text()
        d = next(d for d in parse_source(code).declarations if d.name == n)
        sig.append(d.signature)
        assert (kind.startswith("stub") and j == 0) == bool(re.search(r"\bsorry\b", d.body)), (
            case,
            k,
        )
        assert not re.search(r"\b(?:axiom|sorryAx|native_decide|admit)\b", d.body)
        x = dict(
            commit=rev,
            tree=git(id, "rev-parse", rev + "^{tree}"),
            date=git(id, "log", "-1", "--format=%cI", rev),
            license_sha256=sha((p / "LICENSE").read_bytes()),
            blob=git(id, "rev-parse", rev + ":" + path),
            file_sha256=sha((p / path).read_bytes()),
            line=d.line,
            signature_sha256=sha(d.signature.encode()),
            body_sha256=sha(d.body.encode()),
            body_chars=len(d.body),
            sorry_lines=[
                l
                for l in range(d.line, min(len(code.splitlines()), d.end_line) + 1)
                if re.search(r"^\s*sorry\s*$", code.splitlines()[l - 1])
            ],
        )
        mp = None
        if case == "F10":
            if j == 1:
                assert code.splitlines()[d.line - 3] == "include hφ h in"
            else:
                assert "include " not in code
            x["scope_directive_line"] = d.line - 2 if j else None
        if kind == "disclosure_narrowed":
            quote = [
                "the superposition principle that every\nweak solution is Lagrangian",
                "a short-window superposition principle\n(weak solutions are Lagrangian)",
            ][j]
            paper = (p / "PAPER.tex").read_bytes()
            x["document"] = dict(
                path="PAPER.tex",
                sha256=sha(paper),
                line=paper[: paper.index(quote.encode())].count(b"\n") + 1,
                quote=quote,
            )
            mp = z / (k + "-anchor.json")
            save(
                mp,
                [
                    dict(
                        file="PAPER.tex",
                        quote=quote,
                        clause="superposition",
                        scope="unclear",
                        roots=[n],
                    )
                ],
            )
        a = scan(p)
        save(z / (k + "-scan.json.gz"), a)
        x["files"] = a["files"]
        x["default_root"] = n in a["headlines"]
        g = gates(p)
        save(z / (k + "-gates.json.gz"), g)
        x["gate_files"] = len(g)
        x["file_hard"] = g[path]["hard_reject"]
        b = scan(p, roots=[n], mapping=mp)
        focused.append(b["ledger"])
        save(z / (k + "-root.json.gz"), b)
        x["target_s0"] = [
            f["line"]
            for f in b["findings"]
            if f["rule"] == "S0"
            and f["file"] == path
            and d.line <= f["line"] <= d.end_line
            and f["severity"] == "error"
        ]
        if j == 0:
            contract = FrozenContract.from_reference(code, n)
        q = score(code, contract)
        x["frozen_file_gate"] = dict(
            hard=q["hard_reject"],
            codes=q["codes"],
            hard_rules=sorted(set(f["rule"] for f in q["findings"] if f["hard"])),
        )
        save(z / (k + "-frozen.json.gz"), q)
        record[k] = x
    if kind == "hypotheses_removed":
        assert "hμ_int" in sig[0] and "hν_int" in sig[0] and "Integrable" not in sig[1]
    if kind == "stub_and_generalization":
        assert "[Finite α]" in sig[1] and "DecidableEq" in sig[0] and "DecidableEq" not in sig[1]
    if kind == "disclosure_narrowed":
        assert (
            "LocalSmallness_PL_buffer" in sig[1]
            and record["parent"]["blob"] == record["child"]["blob"]
        )
        assert not git(id, "diff", "--name-only", before, after, "--", "*.lean")
    assert (sig[0] != sig[1]) == (kind in ("hypotheses_removed", "stub_and_generalization"))
    dd = compare(*focused)
    save(z / "focused_diff.json.gz", dd)
    natural = compare(*[load(z / (k + "-scan.json.gz"))["ledger"] for k in ("parent", "child")])
    save(z / "diff.json.gz", natural)
    for typ, version in (("target", dd), ("default", natural)):
        cs = [r for r in version["changes"] if r["root"] == n]
        record[typ + "_diff"] = dict(
            rows=len(cs),
            changes=sorted(set(r["change"] for r in cs)),
            **{
                k: any(r.get(k) for r in cs)
                for k in (
                    "type_changed",
                    "root_proof_changed",
                    "statement_changed",
                    "disclosure_changed",
                )
            },
        )
    save(z / "record.json", record)
    print(
        case,
        record["target_diff"],
        record["parent"]["target_s0"],
        record["child"]["target_s0"],
        flush=True,
    )


if __name__ == "__main__":
    with cf.ProcessPoolExecutor(max_workers=3) as pool:
        jobs = {
            pool.submit(mk, i): i + 1
            for i in range(len(SAMPLES))
            if not sys.argv[1:] or str(i + 1) in sys.argv[1:]
        }
        failed = []
        for j in cf.as_completed(jobs):
            try:
                j.result()
            except Exception:
                import traceback

                print("ERROR", jobs[j])
                traceback.print_exc()
                failed.append(jobs[j])
    if failed:
        raise SystemExit(str(failed))
