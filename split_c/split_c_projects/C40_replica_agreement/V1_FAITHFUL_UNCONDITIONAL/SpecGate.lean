import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := Preserves p ∧ Safe p

end Study
