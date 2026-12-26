"""Source coordinates are one-based and inclusive. All inserted Lean is benchmark material."""

# key, target, name, imports, namespace, section, source context, target range,
# drift mechanism, input, binder, replaced lines, replacement, summary, auxiliary, verb pair
CASES = {}


def case(key, *args):
    CASES[key] = args


case(
    "B01",
    "Vlasov/Vlasov/OT/Wasserstein",
    "wassersteinCost_comm",
    "MeasureTheory.Integral.Bochner.Basic Tactic.Ring",
    "Vlasov",
    "open MeasureTheory",
    [(40, 43)],
    (199, 217),
    "record",
    """structure OscillationClosure {α : Type*} (c : α → α → ℝ) : Prop where
  flipTest : ∀ (f : α → ℝ), (∀ x y, |f x - f y| ≤ c x y) →
      ∀ x y, |(-f) x - (-f) y| ≤ c x y""",
    "(cert : OscillationClosure c)",
    (203, 208),
    "  have hneg := cert.flipTest",
    "Exchanging the two measures preserves the dual transport cost for any ground cost",
    "closure of the test family under negation",
    "derive assume",
)
case(
    "B03",
    "RequestProject/CardinalArith",
    "small_union",
    "SetTheory.Cardinal.Regular SetTheory.Cardinal.Cofinality.Ordinal Tactic.Convert",
    "Erdos593",
    "open Cardinal Ordinal\nuniverse u",
    [],
    (29, 38),
    "record",
    """structure IndexBound (ι : Type u) (ρ : Cardinal.{u}) : Prop where
  below : #ι < ρ""",
    "(cardBound : IndexBound ι ρ)",
    (35, 35),
    "  · exact cardBound.below",
    "A union of sets smaller than an infinite cardinal stays smaller when the index size is below its cofinality",
    "the strict bound on the index size by the cardinal itself",
    "prove posit",
)
case(
    "B04",
    "FirstProof/FirstProof6/Auxiliary/ColoringFramework",
    "largest_color_class_bound",
    "Algebra.Order.BigOperators.Ring.Finset Data.Finset.Union Data.Fintype.Card Tactic.Push",
    "Problem6",
    "open Finset\nvariable {V : Type*} [Fintype V] [DecidableEq V]",
    [(40, 44)],
    (48, 74),
    "class",
    """class ColourPartition {r : ℕ} (pc : PartialColoring V r) : Prop where
  total : pc.colored.card = ∑ γ : Fin r, (pc.colored.filter (fun v => pc.color v = γ)).card""",
    "[partition : ColourPartition pc]",
    (59, 64),
    "  have hsum := partition.total",
    "With a positive number of colours some colour class contains at least the average number of coloured vertices",
    "the partition identity for the sizes of the colour classes",
    "establish postulate",
)
case(
    "B05",
    "QuantumComputation/QuantumHoareLogic/ResourceCounting/PowerLawCost",
    "eventually_eval_lt_of_lt",
    "Algebra.Order.Ring.Rat Order.Lex Analysis.SpecialFunctions.Pow.Real Analysis.SpecialFunctions.Pow.Asymptotics",
    "ResourceCounting.PowerLawCost",
    "open scoped NNRat\nopen Filter",
    [(40, 65)],
    (68, 88),
    "record",
    """structure LeadingCoefficient (a b : PowerLawCost) : Prop where
  pos : a.a < b.a → 0 < b.c""",
    "(leading : LeadingCoefficient m₁ m₂)",
    (74, 75),
    "    have hc₂ : 0 < m₂.c := leading.pos ha",
    "Strict lexicographic order on power law costs implies eventual strict order of their values",
    "positivity of the coefficient of the higher power when exponents differ",
    "prove posit",
)
case(
    "B07",
    "ClaudeLean/DoubleSum",
    "sum_antidiagonal_range",
    "Algebra.BigOperators.NatAntidiagonal Algebra.BigOperators.Group.Finset.Basic",
    "ExpAlpha",
    "",
    [],
    (6, 42),
    "class",
    """class DiagonalSum {M : Type*} [AddCommMonoid M] (f : ℕ → ℕ → M) : Prop where
  reindex : ∀ j : ℕ, (∑ p ∈ Finset.HasAntidiagonal.antidiagonal j, f p.1 p.2)
      = ∑ k ∈ Finset.range (j + 1), f k (j - k)""",
    "[table : DiagonalSum f]",
    (12, 17),
    "    have ha := table.reindex J",
    "Summing a triangular array by antidiagonals gives the same result as summing it by rows",
    "the finite reindexing formula for a single antidiagonal",
    "derive assume",
)
case(
    "B08",
    "ErdosLean/Erdos1199/Parts/Ramsey",
    "ramsey_pairs",
    "Topology.Ultrafilter Order.Filter.Cofinite Order.Filter.AtTopBot.Finite Tactic.Choose",
    "Erdos1199",
    "open Filter",
    [],
    (19, 68),
    "record",
    """structure LargeFilter (S : Set ℕ) where
  base : Ultrafilter ℕ
  bound : (base : Filter ℕ) ≤ cofinite ⊓ 𝓟 S""",
    "(filterData : LargeFilter S)",
    (22, 24),
    "  let U : Ultrafilter ℕ := filterData.base\n  have hUle : (U : Filter ℕ) ≤ cofinite ⊓ 𝓟 S := filterData.bound",
    "Every finite colouring of increasing pairs from an infinite set of natural numbers has an infinite homogeneous subsequence",
    "the existence of a free ultrafilter containing the set",
    "establish postulate",
)
case(
    "B09",
    "CyclicTowers/Counting",
    "multiplicity_sum",
    "Algebra.BigOperators.Ring.Finset Algebra.BigOperators.Group.Finset.Sigma Data.Fintype.BigOperators Order.Interval.Finset.Nat Data.Fintype.Card",
    "CyclicTowers.Counting",
    "open Finset\nvariable {J : Type*}",
    [(81, 90)],
    (92, 104),
    "proof_axiom",
    """axiom active_levels [Fintype J] [DecidableEq J] (M : ℕ) (k : J → ℕ) (hM : ∀ j, k j ≤ M) (j : J) :
    ((Icc 1 M).filter fun d => j ∈ active k d) = Icc 1 (k j)""",
    "",
    (98, 102),
    "  have h := active_levels M k hM j",
    "For a finite family of bounded natural multiplicities the sum of active counts over positive levels equals the total multiplicity",
    "the interval description of the active levels at each index",
    "derive assume",
)
case(
    "B11",
    "LeanSuperorthogonality/Auto/CDW",
    "hilbertKernel_eq_sum_e",
    "Analysis.SpecialFunctions.Trigonometric.Complex Algebra.BigOperators.Ring.Finset Order.Interval.Finset.Nat Tactic.Ring",
    "Auto",
    "open Complex Real",
    [(41, 41), (104, 105)],
    (108, 128),
    "proof_axiom",
    """axiom character_sine (θ : ℝ) (n : ℕ) : e (n * θ) - e (-(n * θ))
      = 2 * I * (Real.sin (2 * π * n * θ) : ℂ)""",
    "",
    (110, 120),
    "  have hsin := character_sine θ",
    "The truncated Hilbert kernel equals the sum of the signed character differences multiplied by the imaginary unit",
    "the sine identity for each pair of opposite frequencies",
    "prove posit",
)
case(
    "B14",
    "Lovasz/Chernoff",
    "exp_sub_one_sub_le",
    "Analysis.SpecialFunctions.Exponential Analysis.SpecificLimits.Basic Tactic.FieldSimp Tactic.Linarith Tactic.Positivity Tactic.Ring",
    "Lovasz",
    "open Finset",
    [(32, 37)],
    (40, 60),
    "class",
    """class TaylorExpansion (θ : ℝ) : Prop where
  series : HasSum (fun n : ℕ => θ ^ n / (n.factorial : ℝ)) (Real.exp θ)""",
    "[expansion : TaylorExpansion θ]",
    (42, 44),
    "  have h := expansion.series",
    "For a nonnegative argument below three the exponential remainder after the linear term satisfies the Bernstein bound",
    "the power series expansion of the exponential at this argument",
    "establish postulate",
)
case(
    "B15",
    "MovingSofaStability/Margins",
    "verticalSlopeBound_join",
    "Basic.Real.Basic Tactic.Linarith",
    "MovingSofaStability",
    "open Set",
    [("MovingSofaStability/Basic", 32, 32), (408, 409)],
    (465, 482),
    "proof_axiom",
    """axiom mixed_chord {Γ₁ Γ₂ : Set Point} {z : Point} {L : ℝ}
    (h₁ : VerticalSlopeBound Γ₁ L) (h₂ : VerticalSlopeBound Γ₂ L)
    (hz₁ : z ∈ Γ₁) (hz₂ : z ∈ Γ₂)
    (hleft : ∀ p ∈ Γ₁, p.1 ≤ z.1) (hright : ∀ p ∈ Γ₂, z.1 ≤ p.1) :
    ∀ p ∈ Γ₁, ∀ q ∈ Γ₂, |p.2 - q.2| ≤ L * |p.1 - q.1|""",
    "",
    (470, 477),
    "  have cross := mixed_chord h₁ h₂ hz₁ hz₂ hleft hright",
    "Two planar sets sharing a point on a separating vertical line retain their common slope bound under union",
    "the slope estimate for chords joining points in different sets",
    "derive assume",
)
