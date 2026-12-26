"""Supplemental Lean replay on the selected proof with real source prerequisites."""

import concurrent.futures as cf
import os
import re
import subprocess as sp
import sys

from base import T, W, load, save, sha
from speccone.parser import parse_source


def replay(case):
    z = T / "evidence/B1" / case
    record = load(z / "record.json")
    versions = {}
    for side in ["child", "parent"]:
        base = W / "history" / case / side
        path = record["path"]
        name = record["root"]
        used = []

        def cut(p, a, b):
            src = base / (p + ".lean")
            s = "".join(src.read_text().splitlines(True)[a - 1 : b])
            used.append(dict(path=p + ".lean", lines=[a, b], sha256=sha(s.encode())))
            return s

        def decls(path, *names):
            raw = (base / path).read_text()
            tab = {d.name.split(".")[-1]: d for d in parse_source(raw).declarations}
            q = ""
            for nm in names:
                d = tab[nm]
                last = d.end_line
                lines = raw.splitlines()
                while last > d.line and (
                    not lines[last - 1].strip() or lines[last - 1].strip().startswith("end ")
                ):
                    last -= 1
                q += cut(path[:-5], d.line, last) + "\n"
            return q

        if case == "F03":
            imports = "Order.PiLex Data.Fintype.Pi Data.Fintype.Order Data.Finset.Union Algebra.Order.BigOperators.Ring.Finset Algebra.BigOperators.Group.Finset.Sigma Data.Finset.Max Tactic.Linarith Tactic.Ring"
            s = cut(path[:-5], 7, len((base / path).read_text().splitlines()))
        if case in ("F07", "F11"):
            imports = "Analysis.SpecialFunctions.Trigonometric.Basic Analysis.Convex.Basic MeasureTheory.Integral.IntervalIntegral.Basic MeasureTheory.Measure.Lebesgue.Basic Tactic.Linarith Tactic.LinearCombination Tactic.FieldSimp Tactic.Ring"
            opt = "MovingSofaOptimality/"
            rig = "MovingSofaUniqueness/Rigidity"
            st = "MovingSofaStability/"
            s = "noncomputable section\nopen Real Set MeasureTheory Filter\nnamespace MovingSofaOptimality\n"
            s += "".join(
                cut(opt + "Basic/Plane", a, b)
                for a, b in [
                    (40, 40),
                    (43, 43),
                    (46, 46),
                    (57, 57),
                    (100, 101),
                    (106, 107),
                    (112, 113),
                    (148, 152),
                ]
            )
            s += "".join(
                cut(opt + "Basic/ConvexBody", a, b)
                for a, b in [(49, 49), (52, 52), (55, 55), (64, 64), (68, 69), (73, 74), (78, 79)]
            )
            s += (
                cut(opt + "Convex/ConvexDomain", 200, 200)
                + cut(opt + "Optimality/Concavity", 112, 113)
                + cut(opt + "Optimality/Variation", 276, 276)
            )
            s += (
                "end MovingSofaOptimality\nopen MovingSofaOptimality\n"
                + cut(rig, 33, 40)
                + cut(rig, 279, 280)
                + cut(rig, 455, 461)
            )
            s += "end MovingSofaUniqueness\nopen MovingSofaUniqueness\nnamespace MovingSofaStability\n"
            late = case == "F11" and side == "child"
            s += cut(st + "Residuals", 25, 35)
            s += "".join(
                cut(st + "Residuals", a, b)
                for a, b in (
                    [(53, 57), (66, 76), (84, 94), (104, 110)]
                    if late
                    else [(49, 53), (62, 64), (72, 82), (92, 98)]
                )
            )
            s += cut(st + "MamikonEnergy", 47, 50) + cut(st + "ResidualMass", 22, 22)
            start = 65 if late else 43
            s += cut(st + "ResidualIntegrability", start, start + 5)
            s += (
                decls(st + "CapCoercivity.lean", "tangent_arcSquare_eq_energy")
                + "end MovingSofaStability\n"
            )
        if case == "F08":
            imports = "Analysis.SpecialFunctions.Trigonometric.Basic Tactic.Linarith Tactic.LinearCombination Tactic.FunProp Tactic.NormNum Topology.Compactness.Compact"
            plane = "MovingSofaOptimality/Basic/Plane"
            cap = "MovingSofaOptimality/Monotone/CapDefs"
            sofa = "MovingSofaOptimality/Sofa/Defs"
            shape = "MovingSofaStability/CapShape"
            s = "noncomputable section\nopen Real Set\nnamespace MovingSofaOptimality\n"
            s += "".join(
                cut(plane, a, b)
                for a, b in [(40, 40), (43, 43), (46, 46), (53, 54), (66, 66), (238, 238)]
            )
            s += (
                cut("MovingSofaOptimality/Basic/ConvexBody", 52, 52)
                + cut(sofa, 103, 103)
                + cut(sofa, 107, 108)
                + cut(sofa, 132, 132)
            )
            s += (
                cut(cap, 35, 35)
                + cut(cap, 38, 38)
                + cut(cap, 87, 88)
                + "end MovingSofaOptimality\nopen MovingSofaOptimality\nnamespace MovingSofaStability\n"
            )
            s += cut("MovingSofaStability/EuclideanGeometry", 26, 26) + cut(shape, 26, 29)
            # Prove this prerequisite locally from the actual inverse rotation so we need no other project modules.
            s += """
private lemma mem_qMinus_iff_slacks (K : Set Point) (t : ℝ) (p : Point) :
    p ∈ qMinus K t ↔ innerSlackU K t p < 0 ∧ innerSlackV K t p < 0 := by
  constructor
  · rintro ⟨q, ⟨h₁,h₂⟩, rfl⟩
    have hu : innerSlackU K t (hallwayMap K t q) = q.1 := by
      simp only [innerSlackU, hallwayMap, dot, rot, uvec, vvec, Prod.fst_add, Prod.smul_fst,
        Prod.snd_add, Prod.smul_snd, smul_eq_mul]
      linear_combination (q.1 + supp K t - 1) * (Real.sin_sq_add_cos_sq t)
    have hv : innerSlackV K t (hallwayMap K t q) = q.2 := by
      simp only [innerSlackV, hallwayMap, dot, rot, uvec, vvec, Prod.fst_add, Prod.smul_fst,
        Prod.snd_add, Prod.smul_snd, smul_eq_mul]
      linear_combination (q.2 + supp K (t + π / 2) - 1) * (Real.sin_sq_add_cos_sq t)
    exact ⟨hu.trans_lt h₁, hv.trans_lt h₂⟩
  · intro h
    refine ⟨(innerSlackU K t p, innerSlackV K t p), h, ?_⟩
    ext <;> simp only [innerSlackU, innerSlackV, hallwayMap, dot, rot, uvec, vvec, Prod.fst_add,
      Prod.smul_fst, Prod.snd_add, Prod.smul_snd, smul_eq_mul]
    · linear_combination p.1 * (Real.sin_sq_add_cos_sq t)
    · linear_combination p.2 * (Real.sin_sq_add_cos_sq t)
"""
            s += (
                cut(shape, 78, 82)
                + decls(path, "compact_floor_witnesses")
                + "end MovingSofaStability\n"
            )
        if case == "F10":
            imports = "Analysis.SpecialFunctions.Trigonometric.Deriv MeasureTheory.Integral.IntervalIntegral.FundThmCalculus MeasureTheory.Integral.IntervalIntegral.IntegrationByParts Tactic.FieldSimp Tactic.Linarith Tactic.LinearCombination Tactic.FunProp Tactic.Convert Tactic.Ring"
            s = "noncomputable section\nopen Real Set MeasureTheory\nnamespace MovingSofaStability\n"
            for m, a, b in [
                ("Residuals", 25, 30),
                ("Residuals", 121, 122),
                ("Residuals", 150, 153),
                ("ODEReconstruction", 23, 103),
                ("ResidualPropagation", 22, 38),
                ("FourArcCoercivity", 21, 34),
                ("TrigKernelIntegrals", 22, 22),
                ("TrigKernelIntegrals", 42, 47),
            ]:
                s += cut("MovingSofaStability/" + m, a, b) + "\n"
            s += cut(path[:-5], 21, len((base / path).read_text().splitlines()))
        if case == "F09":
            imports = "MeasureTheory.Group.Prod MeasureTheory.Measure.Lebesgue.EqHaar MeasureTheory.Measure.Lebesgue.Basic MeasureTheory.Measure.Haar.InnerProductSpace"
            s = (
                "open MeasureTheory\nnoncomputable section\nnamespace MovingSofaOptimality\n"
                + cut("MovingSofaOptimality/Basic/Plane", 73, 73)
                + "end MovingSofaOptimality\nopen MovingSofaOptimality\nnamespace MovingSofaStability\n"
                + cut("MovingSofaStability/EuclideanGeometry", 26, 26)
                + cut(path[:-5], 23, 24)
                + "local instance : Measure.IsAddHaarMeasure (volume : Measure (ℝ × ℝ)) := Measure.prod.instIsAddHaarMeasure _ _\n"
                + decls(path, "area_homotheticBody")
                + "end MovingSofaStability\n"
            )
        if case == "F04":
            imports = "Analysis.Convex.SpecificFunctions.Basic Analysis.Convex.Jensen Algebra.BigOperators.Field Analysis.SpecialFunctions.Exponential Analysis.SpecificLimits.Basic Analysis.SpecialFunctions.Pow.Real Tactic.FieldSimp Tactic.Linarith Tactic.Positivity Tactic.Ring Tactic.GCongr Tactic.SplitIfs Tactic.Push Tactic.FinCases Tactic.NormNum Data.Fintype.Pi Data.Fintype.BigOperators Combinatorics.SimpleGraph.Matching Algebra.BigOperators.Group.Finset.Sigma Algebra.BigOperators.Group.Finset.Pi"
            s = (
                cut("Lovasz/Defs", 26, 86)
                + "\n"
                + cut("Lovasz/Chernoff", 20, 28)
                + "\nend Lovasz\nend\n"
                + cut(path[:-5], 7, len((base / path).read_text().splitlines()))
            )
        if case == "F01":
            imports = "MeasureTheory.Integral.Bochner.Basic MeasureTheory.Measure.FiniteMeasureExt MeasureTheory.Measure.Regular MeasureTheory.Integral.BoundedContinuousFunction Topology.MetricSpace.ThickenedIndicator Analysis.SpecificLimits.Basic Tactic.FieldSimp Tactic.Linarith Tactic.Positivity Tactic.Ring Tactic.GCongr Tactic.Push"
            s = (
                "open MeasureTheory\nnamespace Vlasov\nprivate lemma zero_le (a : ENNReal) : 0 ≤ a := bot_le\n"
                + decls(
                    path,
                    "wassersteinCost",
                    "lipschitzWith_one_iff_oscillation",
                    "wasserstein1",
                    "wassersteinCost_self",
                    "wasserstein1_self",
                    "wassersteinCost_dual_lower_bound",
                    "wasserstein1_dual_lower_bound",
                    "integral_boundedContinuous_eq_of_integral_lipschitz_eq",
                    "wasserstein1_eq_zero_iff_measure_eq",
                )
                + "end Vlasov\n"
            )
        code = (
            "".join("import Mathlib." + m + "\n" for m in imports.split())
            + "\n"
            + s
            + "\n#check @"
            + name
            + "\n#print axioms "
            + name
            + "\n"
        )
        if case == "F11":
            code += "#print axioms MovingSofaStability.tangent_arcSquare_eq_energy\n"
        assert not re.search(
            r"(?m)^\s*(#eval|run_cmd|run_tac|initialize|unsafe|partial|elab|macro|axiom)\b", code
        )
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
        src = W / (case + "-" + side + ".lean")
        src.write_text(code)
        res = sp.run(
            [str(lean) if lean.exists() else "lean", "--stdin"],
            env=dict(os.environ, LEAN_PATH=os.pathsep.join(lp), LEAN_NUM_THREADS="2"),
            input=code,
            text=True,
            stdout=sp.PIPE,
            stderr=sp.STDOUT,
            timeout=200,
        )
        (W / (case + "-" + side + ".log")).write_text(res.stdout)
        if res.returncode:
            print("ERROR", case, side, res.stdout[:370], flush=True)
            return False
        axs = re.search(r"depends on axioms: \[([^\]]*)\]", res.stdout, re.S)
        actual = sorted(s.strip() for s in axs[1].split(",")) if axs else []
        assert actual
        extra = set(actual) - {"propext", "Classical.choice", "Quot.sound"}
        assert extra == (
            {"sorryAx"} if (side == "parent" and case != "F01") or case == "F07" else set()
        ), (case, side, actual)
        versions[side] = dict(
            source_sha256=sha(code.encode()),
            imports=imports.split(),
            segments=used,
            output=res.stdout,
            axioms=actual,
            exit=res.returncode,
        )
        if case == "F11":
            second = re.findall(r"depends on axioms: \[([^\]]*)\]", res.stdout, re.S)
            assert len(second) == 2
            dep = sorted(w.strip() for w in second[1].split(","))
            assert ("sorryAx" in dep) == (side == "parent")
            versions[side]["downstream_axioms"] = dep
        print(case, side, actual, flush=True)
    save(z / "lean.json", versions)
    return True


if __name__ == "__main__":
    with cf.ProcessPoolExecutor(max_workers=3) as pool:
        cases = sys.argv[1:] or ["F01", "F03", "F04", "F07", "F08", "F09", "F10", "F11"]
        if not all(list(pool.map(replay, cases))):
            raise SystemExit(1)
