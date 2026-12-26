/-
Copyright (c) 2026 FrenzyMath. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
-/
-- Local benchmark adaptation of frenzymath/Archon-FirstProof-Results at 35550f2bc0a58289bbe2342a64f10a46ada0f52f.
-- Selected declarations and imports. See LICENSE and source attribution.
import FirstProof.FirstProof6.Auxiliary.Context

noncomputable section
open Finset
variable {V : Type*} [Fintype V]
namespace Problem6

class ColourPartition {r : ℕ} (pc : PartialColoring V r) : Prop where
  total : pc.colored.card = ∑ γ : Fin r, (pc.colored.filter (fun v => pc.color v = γ)).card

end Problem6
