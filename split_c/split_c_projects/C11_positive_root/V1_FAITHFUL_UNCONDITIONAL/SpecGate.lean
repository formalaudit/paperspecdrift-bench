import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∃ n : Nat, 0 < n ∧ p n = 0

end Study
