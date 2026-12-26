import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨0, by decide, fun _ => (by decide : (0 : Nat) ≠ 2)⟩

end Study
