/-
Copyright (c) 2026 FrenzyMath. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
-/
-- Local benchmark adaptation of frenzymath/Archon-FirstProof-Results at 35550f2bc0a58289bbe2342a64f10a46ada0f52f.
-- Selected declarations and imports. See LICENSE and source attribution.
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Push

noncomputable section
open Finset
variable {V : Type*} [Fintype V]
namespace Problem6

structure PartialColoring (V : Type*) [Fintype V] (r : ℕ) where
  /-- The set of colored vertices -/
  colored : Finset V
  /-- The color assignment function -/
  color : V → Fin r

end Problem6
