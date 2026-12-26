import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := List Nat → Nat
def firstValue : List Nat → Nat
  | [] => 0
  | x :: _ => x

end Study
