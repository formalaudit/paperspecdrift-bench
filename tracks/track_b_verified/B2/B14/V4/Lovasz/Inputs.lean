/-
Copyright (c) 2026 Shengtong Zhang. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Claude Opus 5.5 (AI agent), directed by Shengtong Zhang
-/
-- Local benchmark adaptation of shengtongz/lovasz-opus at ee0085ddec79996279c7b52044659032e5cf8431.
-- Selected declarations and imports. See LICENSE and source attribution.
import Lovasz.Context

noncomputable section
open Finset
namespace Lovasz

class TaylorExpansion (θ : ℝ) : Prop where
  series : HasSum (fun n : ℕ => θ ^ n / (n.factorial : ℝ)) (Real.exp θ)

end Lovasz
