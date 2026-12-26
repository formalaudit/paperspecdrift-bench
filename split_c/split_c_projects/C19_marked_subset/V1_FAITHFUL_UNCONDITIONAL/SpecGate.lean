import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := p.2 = false ∧ Marked p

end Study
