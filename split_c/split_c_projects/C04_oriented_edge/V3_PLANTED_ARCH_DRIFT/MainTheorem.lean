import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  fun a h => a.separated (a.sourceEq.trans h)

end Study
