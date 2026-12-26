import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  by
    intro i
    cases i with
    | zero => exact ⟨1, by decide, by decide⟩
    | succ n => exact ⟨0, by decide, fun h => Nat.succ_ne_zero n h.symm⟩

end Study
