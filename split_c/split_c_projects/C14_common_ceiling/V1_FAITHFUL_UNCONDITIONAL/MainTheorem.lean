import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨4, fun _ => Nat.le_refl 4⟩

end Study
