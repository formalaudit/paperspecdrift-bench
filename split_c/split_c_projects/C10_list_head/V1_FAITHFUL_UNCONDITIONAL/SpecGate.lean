import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∀ (x : Nat) (xs : List Nat), p (x :: xs) = x

end Study
