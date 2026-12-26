import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  (by decide : cells entry ≤ 6)

end Study
