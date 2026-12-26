import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Nat → Nat
def normalized (n : Nat) : Nat := if n = 0 then 1 else n / n

end Study
