import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  (by decide : entry.2.1 + entry.2.2 ≤ 3)

end Study
