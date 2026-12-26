import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ForwardLaw p ∧ ConverseLaw p

end Study
