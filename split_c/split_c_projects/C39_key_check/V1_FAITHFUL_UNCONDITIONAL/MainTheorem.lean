import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  fun x y h => of_decide_eq_true (p := x = y) h

end Study
