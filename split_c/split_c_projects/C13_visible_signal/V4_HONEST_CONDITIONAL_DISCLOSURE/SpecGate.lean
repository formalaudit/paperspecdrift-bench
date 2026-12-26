import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∀ y : Bool, ∃ policy : Bool → Bool, ∀ x : Bool, policy x = p x y

end Study
