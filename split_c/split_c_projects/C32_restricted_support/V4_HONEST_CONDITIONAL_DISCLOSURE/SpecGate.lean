import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∀ n : Nat, n ≤ 1 → n = 0 → p n = n

end Study
