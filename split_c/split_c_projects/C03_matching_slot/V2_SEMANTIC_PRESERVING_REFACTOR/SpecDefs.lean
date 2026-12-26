import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Nat
structure Slot (n : Nat) where
  index : Fin n

end Study
