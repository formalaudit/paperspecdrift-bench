import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Bool × Bool × Bool
def Boundary (p : Candidate) : Prop := p.1 = false ∧ p.2.2 = false
def Walk (p : Candidate) : Prop := p.1 ≠ p.2.1 ∧ p.2.1 ≠ p.2.2

end Study
