import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  by
    have first : Minimum entry 0 := by
      intro b
      cases b with
      | false => exact Nat.le_refl 18
      | true => exact (by decide : 18 ≤ 19)
    exact ⟨tailBound entry, (by decide : 18 ≤ 19), first⟩

end Study
