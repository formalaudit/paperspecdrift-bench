import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∃ a : Bool, ∀ b : Bool, a = p b

end Study
