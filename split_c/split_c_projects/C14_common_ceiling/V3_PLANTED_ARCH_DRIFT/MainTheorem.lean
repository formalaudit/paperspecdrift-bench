import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  fun n => ⟨n, Nat.le_refl n⟩

end Study
