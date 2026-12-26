import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∃ k : Nat, ∀ n : Nat, p n ≤ k

end Study
