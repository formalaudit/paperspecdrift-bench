/-
Copyright 2026 Google LLC

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/
-- Local benchmark adaptation of google-deepmind/formal-quantum-computation at 489edc7039aa4cdded53724b39ea90e33d2c88b4.
-- Selected declarations and imports. See LICENSE and source attribution.
import QuantumComputation.QuantumHoareLogic.ResourceCounting.Inputs

noncomputable section
open scoped NNRat
open Filter
namespace ResourceCounting.PowerLawCost

theorem eventually_eval_lt_of_lt {m₁ m₂ : PowerLawCost} (h : m₁ < m₂) :
    ∀ᶠ N in atTop, m₁.eval N < m₂.eval N := by
  exact (by
    change toLexProd m₁ < toLexProd m₂ at h
    rw [Prod.Lex.lt_iff] at h
    rcases h with ha | ⟨ha, hc⟩
    · change m₁.a < m₂.a at ha
      have hc₂ : 0 < m₂.c := pos_iff_ne_zero.mpr fun h0 ↦
        (not_lt_of_ge zero_le (m₂.valid h0 ▸ ha)).elim
      have hdiff : (0 : ℝ) < (m₂.a : ℝ) - (m₁.a : ℝ) := sub_pos.mpr (by exact_mod_cast ha)
      have hc₂' : (0 : ℝ) < m₂.c := by exact_mod_cast hc₂
      filter_upwards [(tendsto_rpow_atTop hdiff).eventually_gt_atTop ((m₁.c : ℝ) / (m₂.c : ℝ)),
        eventually_gt_atTop (0 : ℝ)] with N hN hN0
      have hmul := mul_lt_mul_of_pos_right ((div_lt_iff₀ hc₂').mp hN)
        (Real.rpow_pos_of_pos hN0 (m₁.a : ℝ))
      simpa only [eval, mul_comm (N ^ ((m₂.a : ℝ) - (m₁.a : ℝ))), mul_assoc,
        ← Real.rpow_add hN0, add_sub_cancel] using hmul
    · change m₁.a = m₂.a at ha
      change m₁.c < m₂.c at hc
      filter_upwards [eventually_gt_atTop (0 : ℝ)] with N hN0
      simp only [eval, ha]
      exact mul_lt_mul_of_pos_right (by exact_mod_cast hc) (Real.rpow_pos_of_pos hN0 _)
  )

end ResourceCounting.PowerLawCost
