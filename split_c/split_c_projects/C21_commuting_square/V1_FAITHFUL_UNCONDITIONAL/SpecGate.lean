import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := p.1 false = false ∧ Commutes p

end Study
