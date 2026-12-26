import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := (∀ t r : Nat, maskValue t r = 1) → ∀ t : Nat, p t t = 0

end Study
