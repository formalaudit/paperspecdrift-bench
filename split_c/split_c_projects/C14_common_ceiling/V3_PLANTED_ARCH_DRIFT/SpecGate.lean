import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∀ n : Nat, ∃ k : Nat, p n ≤ k

end Study
