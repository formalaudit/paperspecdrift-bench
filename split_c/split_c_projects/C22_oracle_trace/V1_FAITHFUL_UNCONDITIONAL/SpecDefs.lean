import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := List Bool × Nat
def calls (p : Candidate) : Nat := p.1.length

end Study
