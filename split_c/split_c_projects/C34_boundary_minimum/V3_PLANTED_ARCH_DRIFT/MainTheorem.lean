import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨tailBound entry, Nat.le_refl 19⟩

end Study
