import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := TailStep p ∧ Initial p

end Study
