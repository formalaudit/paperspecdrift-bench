import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  by intro x; cases x <;> rfl

end Study
