/-
Copyright (c) 2026 FrenzyMath. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
-/
-- Local benchmark adaptation of frenzymath/Archon-FirstProof-Results at 35550f2bc0a58289bbe2342a64f10a46ada0f52f.
-- Selected declarations and imports. See LICENSE and source attribution.
import FirstProof.FirstProof6.Auxiliary.Inputs

noncomputable section
open Finset
variable {V : Type*} [Fintype V]
namespace Problem6

lemma largest_color_class_bound
    (pc : PartialColoring V r) (hr : 0 < r) :
    ∃ γ : Fin r,
      (pc.colored.filter (fun v => pc.color v = γ)).card * r ≥
        pc.colored.card := by
  exact (by
    classical
    -- Pigeonhole: color classes partition pc.colored; sum of sizes = |T|;
    -- max size ≥ average = |T|/r.
    by_contra hall
    push_neg at hall
    -- Color classes partition pc.colored
    have hsum : pc.colored.card =
        ∑ γ : Fin r, (pc.colored.filter (fun v => pc.color v = γ)).card := by
      rw [← Finset.card_biUnion]
      · congr 1; ext v; simp [Finset.mem_biUnion, Finset.mem_filter]
      · intro i _ j _ hij
        exact Finset.disjoint_filter.mpr fun _ _ h1 h2 => hij (h1 ▸ h2)
    -- Each color class * r < |T|, so sum * r < r * |T|
    have hlt : ∑ γ : Fin r, (pc.colored.filter (fun v => pc.color v = γ)).card * r <
        ∑ _ : Fin r, pc.colored.card :=
      Finset.sum_lt_sum (fun γ _ => le_of_lt (hall γ))
        ⟨⟨0, hr⟩, Finset.mem_univ _, hall ⟨0, hr⟩⟩
    -- LHS = |T| * r, RHS = r * |T|, contradiction
    rw [← Finset.sum_mul] at hlt
    rw [Finset.sum_const_nat (fun _ _ => rfl), Finset.card_univ, Fintype.card_fin] at hlt
    rw [hsum, Nat.mul_comm] at hlt
    exact lt_irrefl _ hlt
  )

end Problem6
