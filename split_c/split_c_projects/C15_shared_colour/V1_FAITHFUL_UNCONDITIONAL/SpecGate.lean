import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∃ a : Bool, West p a ∧ East p a

end Study
