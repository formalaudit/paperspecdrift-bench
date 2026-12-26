import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  by intro t; change (if t = t then (0 : Nat) else 1) = 0; exact if_pos rfl

end Study
