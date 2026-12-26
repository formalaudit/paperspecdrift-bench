import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  fun _ _ r _ => False.elim (r.2 r.1)

end Study
