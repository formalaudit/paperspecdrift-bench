-- Local benchmark adaptation of gvconly/efunctions-lean at fb06aa4171459cd7ba8cc5e76a6dcaf610cffa09.
-- Selected declarations and imports. See LICENSE and source attribution.
import ClaudeLean.Context

noncomputable section

namespace ExpAlpha

class DiagonalSum {M : Type*} [AddCommMonoid M] (f : ℕ → ℕ → M) : Prop where
  reindex : ∀ j : ℕ, (∑ p ∈ Finset.HasAntidiagonal.antidiagonal j, f p.1 p.2)
      = ∑ k ∈ Finset.range (j + 1), f k (j - k)

end ExpAlpha
