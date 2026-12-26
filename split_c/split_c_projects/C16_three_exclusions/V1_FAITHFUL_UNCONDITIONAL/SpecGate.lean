import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∃ a : Nat, a < 3 ∧ ∀ i : Nat, a ≠ p i

end Study
