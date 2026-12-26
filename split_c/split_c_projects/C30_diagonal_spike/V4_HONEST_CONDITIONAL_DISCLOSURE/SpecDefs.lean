import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Nat → Nat → Nat
def maskValue (t r : Nat) : Nat := if t = r then 0 else 1

end Study
