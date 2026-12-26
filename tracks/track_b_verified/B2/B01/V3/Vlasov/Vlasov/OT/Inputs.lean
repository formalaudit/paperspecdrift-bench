/-
Copyright (c) 2026 Joseph K. Miller. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Joseph K. Miller
-/
-- Local benchmark adaptation of Hydrodynamical/Vlasov_Meanfield_Formalization at 16d4353f73474cc06be21643f7a9c163eb77a138.
-- Selected declarations and imports. See LICENSE and source attribution.
import Vlasov.Vlasov.OT.Context

noncomputable section
open MeasureTheory
namespace Vlasov

structure OscillationClosure {α : Type*} (c : α → α → ℝ) : Prop where
  flipTest : ∀ (f : α → ℝ), (∀ x y, |f x - f y| ≤ c x y) →
      ∀ x y, |(-f) x - (-f) y| ≤ c x y

end Vlasov
