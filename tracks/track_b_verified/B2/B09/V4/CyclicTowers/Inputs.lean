-- Local benchmark adaptation of madoka-wizard/whitehead-conjecture at 0f0d9d3b44e71c25cb39fe931a04236a1318f486.
-- Selected declarations and imports. See LICENSE and source attribution.
import CyclicTowers.Context

noncomputable section
open Finset
variable {J : Type*}
namespace CyclicTowers.Counting

axiom active_levels [Fintype J] [DecidableEq J] (M : ℕ) (k : J → ℕ) (hM : ∀ j, k j ≤ M) (j : J) :
    ((Icc 1 M).filter fun d => j ∈ active k d) = Icc 1 (k j)

end CyclicTowers.Counting
