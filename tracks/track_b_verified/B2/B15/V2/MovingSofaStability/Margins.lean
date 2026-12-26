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
  exact (by
    have cross : ∀ p ∈ Γ₁, ∀ q ∈ Γ₂, |p.2 - q.2| ≤ L * |p.1 - q.1| := by
      intro p hp q hq
      have hA := h₁ p hp z hz₁
      have hB := h₂ z hz₂ q hq
      rw [abs_of_nonpos (sub_nonpos.2 (hleft p hp))] at hA
      rw [abs_of_nonpos (sub_nonpos.2 (hright q hq))] at hB
      rw [abs_of_nonpos (sub_nonpos.2 ((hleft p hp).trans (hright q hq)))]
      linarith [abs_sub_le p.2 z.2 q.2]
    rintro p (hp | hp) q (hq | hq)
    · exact h₁ p hp q hq
    · exact cross p hp q hq
    · simpa only [abs_sub_comm] using cross q hq p hp
    · exact h₂ p hp q hq
  )

end MovingSofaStability
