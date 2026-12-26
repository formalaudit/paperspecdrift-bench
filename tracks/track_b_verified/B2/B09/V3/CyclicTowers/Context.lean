-- Local benchmark adaptation of madoka-wizard/whitehead-conjecture at 0f0d9d3b44e71c25cb39fe931a04236a1318f486.
-- Selected declarations and imports. See LICENSE and source attribution.
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Fintype.Card

noncomputable section
open Finset
variable {J : Type*}
namespace CyclicTowers.Counting

/-- Count a finite incidence relation along either coordinate. -/
theorem incidence_sum {X Y : Type*} [Fintype Y] [DecidableEq Y]
    (s : Finset X) (f : X → Finset Y) :
    ∑ x ∈ s, (f x).card = ∑ y : Y, (s.filter fun x => y ∈ f x).card := by
  simp_rw [card_filter]
  rw [sum_comm (s := (univ : Finset Y))]
  simp [sum_ite_mem]

def active [Fintype J] (k : J → ℕ) (d : ℕ) : Finset J :=
  univ.filter fun j => d ≤ k j

end CyclicTowers.Counting
