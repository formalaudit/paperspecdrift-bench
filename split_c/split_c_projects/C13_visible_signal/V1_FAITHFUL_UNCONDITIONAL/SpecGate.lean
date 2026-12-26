import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∃ policy : Bool → Bool, ∀ x y : Bool, policy x = p x y

end Study
