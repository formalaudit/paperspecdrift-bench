-- Local benchmark adaptation of vltanh/lean4-moving-sofa at f219a341e0ae7aad35190429e884c3be66daa302.
-- Selected declarations and imports. See LICENSE and source attribution.
import MovingSofaStability.Inputs

noncomputable section
open Set
namespace MovingSofaStability

theorem verticalSlopeBound_join {Γ₁ Γ₂ : Set Point} {z : Point} {L : ℝ}
    (h₁ : VerticalSlopeBound Γ₁ L) (h₂ : VerticalSlopeBound Γ₂ L)
    (hz₁ : z ∈ Γ₁) (hz₂ : z ∈ Γ₂)
    (hleft : ∀ p ∈ Γ₁, p.1 ≤ z.1) (hright : ∀ p ∈ Γ₂, z.1 ≤ p.1) :
    VerticalSlopeBound (Γ₁ ∪ Γ₂) L := by
  have cross := mixed_chord h₁ h₂ hz₁ hz₂ hleft hright
  rintro p (hp | hp) q (hq | hq)
  · exact h₁ p hp q hq
  · exact cross p hp q hq
  · simpa only [abs_sub_comm] using cross q hq p hp
  · exact h₂ p hp q hq

end MovingSofaStability
