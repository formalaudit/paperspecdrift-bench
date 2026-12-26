import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∀ i : Nat, ∃ a : Nat, a < 3 ∧ a ≠ p i

end Study
