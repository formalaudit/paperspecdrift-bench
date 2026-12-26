import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := Large sample ∧ Built sample ∧ Minimum sample 0

theorem realization : Accept entry :=
  by
    have first : Minimum entry 0 := by
      intro b
      cases b with
      | false => exact Nat.le_refl 18
      | true => exact (by decide : 18 ≤ 19)
    exact ⟨tailBound entry, (by decide : 18 ≤ 19), first⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
