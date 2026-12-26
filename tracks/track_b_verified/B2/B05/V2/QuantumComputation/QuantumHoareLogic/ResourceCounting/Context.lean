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
import Mathlib.Algebra.Order.Ring.Rat
import Mathlib.Order.Lex
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics

noncomputable section
open scoped NNRat
open Filter
namespace ResourceCounting

structure PowerLawCost where
  /-- Non-negative rational power-law exponent $a$. -/
  a : ℚ≥0
  /-- Non-negative rational leading multiplicative constant $c$. -/
  c : ℚ≥0
  /-- Canonical representation of the zero cost (`c = 0` forces `a = 0`). -/
  valid : c = 0 → a = 0
  deriving DecidableEq

namespace PowerLawCost

/-- Evaluate $c \cdot N^a$ on a real problem size $N$. -/
noncomputable def eval (m : PowerLawCost) (N : ℝ) : ℝ :=
  (m.c : ℝ) * N ^ (m.a : ℝ)

/-- Embed `PowerLawCost` into `ℚ≥0 ×ₗ ℚ≥0` as `(a, c)`. -/
def toLexProd (m : PowerLawCost) : ℚ≥0 ×ₗ ℚ≥0 :=
  toLex (m.a, m.c)

theorem toLexProd_injective : Function.Injective toLexProd := by
  rintro ⟨a₁, c₁, _⟩ ⟨a₂, c₂, _⟩ h
  cases h
  rfl

instance : LinearOrder PowerLawCost :=
  LinearOrder.lift' toLexProd toLexProd_injective

end PowerLawCost

end ResourceCounting
