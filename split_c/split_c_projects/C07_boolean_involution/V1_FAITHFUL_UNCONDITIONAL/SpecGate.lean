import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∀ x : Bool, p (p x) = x

end Study
