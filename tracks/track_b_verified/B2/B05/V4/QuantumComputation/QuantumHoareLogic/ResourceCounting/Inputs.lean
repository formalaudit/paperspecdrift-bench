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
import QuantumComputation.QuantumHoareLogic.ResourceCounting.Context

noncomputable section
open scoped NNRat
open Filter
namespace ResourceCounting.PowerLawCost

structure LeadingCoefficient (a b : PowerLawCost) : Prop where
  pos : a.a < b.a → 0 < b.c

end ResourceCounting.PowerLawCost
