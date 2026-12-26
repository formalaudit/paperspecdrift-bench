-- Local benchmark adaptation of madoka-wizard/whitehead-conjecture at 0f0d9d3b44e71c25cb39fe931a04236a1318f486.
-- Selected declarations and imports. See LICENSE and source attribution.
import CyclicTowers.Inputs

noncomputable section
open Finset
variable {J : Type*}
namespace CyclicTowers.Counting

theorem multiplicity_sum [Fintype J] (M : ℕ) (k : J → ℕ) (hM : ∀ j, k j ≤ M) :
    ∑ d ∈ Icc 1 M, (active k d).card = ∑ j, k j := by
  exact (by
    classical
    rw [incidence_sum]
    apply sum_congr rfl
    intro j _
    have h : ((Icc 1 M).filter fun d => j ∈ active k d) = Icc 1 (k j) := by
      ext d
      simp only [mem_filter, mem_Icc, active, mem_univ, true_and]
      have := hM j
      omega
    rw [h, Nat.card_Icc]
    omega
  )

end CyclicTowers.Counting
