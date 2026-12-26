import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  fun h => False.elim (diagonalConflict h)

end Study
