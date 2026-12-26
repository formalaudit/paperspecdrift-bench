import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := (snapshot p).2 = false

end Study
