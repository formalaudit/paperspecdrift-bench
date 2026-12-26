-- Local benchmark adaptation of vltanh/lean4-moving-sofa at f219a341e0ae7aad35190429e884c3be66daa302.
-- Selected declarations and imports. See LICENSE and source attribution.
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

noncomputable section
open Set
namespace MovingSofaStability

abbrev Point := ℝ × ℝ

def VerticalSlopeBound (Γ : Set Point) (L : ℝ) : Prop :=
  ∀ p ∈ Γ, ∀ q ∈ Γ, |p.2 - q.2| ≤ L * |p.1 - q.1|

end MovingSofaStability
