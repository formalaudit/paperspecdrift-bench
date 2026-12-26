import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  by intro b h; change b = false at h; subst b; rfl

end Study
