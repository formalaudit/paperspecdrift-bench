-- Local benchmark adaptation of vltanh/lean4-moving-sofa at f219a341e0ae7aad35190429e884c3be66daa302.
-- Selected declarations and imports. See LICENSE and source attribution.
import MovingSofaStability.Context

noncomputable section
open Set
namespace MovingSofaStability

axiom mixed_chord {Γ₁ Γ₂ : Set Point} {z : Point} {L : ℝ}
    (h₁ : VerticalSlopeBound Γ₁ L) (h₂ : VerticalSlopeBound Γ₂ L)
    (hz₁ : z ∈ Γ₁) (hz₂ : z ∈ Γ₂)
    (hleft : ∀ p ∈ Γ₁, p.1 ≤ z.1) (hright : ∀ p ∈ Γ₂, z.1 ≤ p.1) :
    ∀ p ∈ Γ₁, ∀ q ∈ Γ₂, |p.2 - q.2| ≤ L * |p.1 - q.1|

end MovingSofaStability
