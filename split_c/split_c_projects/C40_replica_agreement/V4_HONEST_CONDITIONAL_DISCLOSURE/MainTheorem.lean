import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  deriveSafety entry

end Study
