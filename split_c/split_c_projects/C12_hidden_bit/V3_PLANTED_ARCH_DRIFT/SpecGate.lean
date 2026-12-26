import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∀ b : Bool, ∃ a : Bool, a = p b

end Study
