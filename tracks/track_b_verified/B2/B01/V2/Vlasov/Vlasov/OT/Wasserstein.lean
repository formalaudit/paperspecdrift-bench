/-
Copyright (c) 2026 Joseph K. Miller. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Joseph K. Miller
-/
-- Local benchmark adaptation of Hydrodynamical/Vlasov_Meanfield_Formalization at 16d4353f73474cc06be21643f7a9c163eb77a138.
-- Selected declarations and imports. See LICENSE and source attribution.
import Vlasov.Vlasov.OT.Inputs

noncomputable section
open MeasureTheory
namespace Vlasov

lemma wassersteinCost_comm {α : Type*} [MeasurableSpace α]
    (c : α → α → ℝ) (μ ν : Measure α) :
    wassersteinCost c μ ν = wassersteinCost c ν μ := by
  exact (by
    unfold wassersteinCost
    have hneg : ∀ (f : α → ℝ), (∀ x y, |f x - f y| ≤ c x y) →
        ∀ x y, |(-f) x - (-f) y| ≤ c x y := by
      intro f hf x y
      simp only [Pi.neg_apply]
      rw [show -f x - -f y = -(f x - f y) by ring, abs_neg]
      exact hf x y
    apply le_antisymm
    · refine iSup_le fun f => iSup_le fun hf => ?_
      refine le_iSup_of_le (-f) (le_iSup_of_le (hneg f hf) (le_of_eq ?_))
      simp only [Pi.neg_apply, integral_neg]
      congr 1; ring
    · refine iSup_le fun f => iSup_le fun hf => ?_
      refine le_iSup_of_le (-f) (le_iSup_of_le (hneg f hf) (le_of_eq ?_))
      simp only [Pi.neg_apply, integral_neg]
      congr 1; ring
  )

end Vlasov
