import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∀ b : Bool, InRange b → p b = !b

end Study
