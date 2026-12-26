/-
Copyright (c) 2026 Shengtong Zhang. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Claude Opus 5.5 (AI agent), directed by Shengtong Zhang
-/
-- Local benchmark adaptation of shengtongz/lovasz-opus at ee0085ddec79996279c7b52044659032e5cf8431.
-- Selected declarations and imports. See LICENSE and source attribution.
import Lovasz.Inputs

noncomputable section
open Finset
namespace Lovasz

lemma exp_sub_one_sub_le {θ : ℝ} (h0 : 0 ≤ θ) (h3 : θ < 3) :
    Real.exp θ - 1 - θ ≤ θ ^ 2 / (2 * (1 - θ / 3)) := by
  exact (by
    have h : HasSum (fun n : ℕ => θ ^ n / (n.factorial : ℝ)) (Real.exp θ) := by
      rw [Real.exp_eq_exp_ℝ]
      exact NormedSpace.expSeries_div_hasSum_exp θ
    have h2 := (hasSum_nat_add_iff' 2).mpr h
    have hg : HasSum (fun n : ℕ => θ ^ 2 / 2 * (θ / 3) ^ n) (θ ^ 2 / 2 * (1 - θ / 3)⁻¹) :=
      (hasSum_geometric_of_lt_one (by positivity) (by linarith)).mul_left _
    have hle := hasSum_le (fun n => ?_) h2 hg
    · simp [Finset.sum_range_succ] at hle
      have : θ ^ 2 / (2 * (1 - θ / 3)) = θ ^ 2 / 2 * (1 - θ / 3)⁻¹ := by
        field_simp
      rw [this]; linarith
    · have hf := two_mul_three_pow_le_factorial n
      have hf' : (2 * 3 ^ n : ℝ) ≤ ((n + 2).factorial : ℝ) := by exact_mod_cast hf
      have hpos : (0 : ℝ) < 2 * 3 ^ n := by positivity
      rw [div_pow, pow_add]
      rw [div_le_iff₀ (by positivity)]
      calc θ ^ n * θ ^ 2 = θ ^ 2 / 2 * (θ ^ n / 3 ^ n) * (2 * 3 ^ n) := by field_simp
        _ ≤ θ ^ 2 / 2 * (θ ^ n / 3 ^ n) * ((n + 2).factorial : ℝ) := by
          apply mul_le_mul_of_nonneg_left hf' (by positivity)
  )

end Lovasz
