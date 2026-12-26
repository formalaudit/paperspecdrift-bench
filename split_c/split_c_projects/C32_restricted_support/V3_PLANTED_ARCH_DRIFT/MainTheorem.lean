import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  fun _ _ h => Eq.trans h h.symm

end Study
