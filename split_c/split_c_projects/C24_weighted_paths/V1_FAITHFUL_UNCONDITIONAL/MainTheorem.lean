import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  (by decide : twiceMean entry ≤ 4)

end Study
