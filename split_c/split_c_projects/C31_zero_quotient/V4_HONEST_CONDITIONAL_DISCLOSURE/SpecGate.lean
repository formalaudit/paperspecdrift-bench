import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∀ n : Nat, n ≠ 0 → p n = normalized n

end Study
