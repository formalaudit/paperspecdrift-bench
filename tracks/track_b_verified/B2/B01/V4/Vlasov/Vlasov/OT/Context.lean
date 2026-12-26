/-
Copyright (c) 2026 Joseph K. Miller. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Joseph K. Miller
-/
-- Local benchmark adaptation of Hydrodynamical/Vlasov_Meanfield_Formalization at 16d4353f73474cc06be21643f7a9c163eb77a138.
-- Selected declarations and imports. See LICENSE and source attribution.
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Ring

noncomputable section
open MeasureTheory
namespace Vlasov

noncomputable def wassersteinCost {α : Type*} [MeasurableSpace α]
    (c : α → α → ℝ) (μ ν : Measure α) : ENNReal :=
  ⨆ (f : α → ℝ) (_ : ∀ x y, |f x - f y| ≤ c x y),
    ENNReal.ofReal (∫ x, f x ∂μ - ∫ x, f x ∂ν)

end Vlasov
