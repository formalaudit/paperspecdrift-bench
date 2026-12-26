-- Local benchmark adaptation of hongjin-he/erdos-lean at efede9693a3192e324bc092e5510f16a2aff1804.
-- Selected declarations and imports. See LICENSE and source attribution.
import ErdosLean.Erdos1199.Parts.Context

noncomputable section
open Filter
namespace Erdos1199

structure LargeFilter (S : Set ℕ) where
  base : Ultrafilter ℕ
  bound : (base : Filter ℕ) ≤ cofinite ⊓ 𝓟 S

end Erdos1199
