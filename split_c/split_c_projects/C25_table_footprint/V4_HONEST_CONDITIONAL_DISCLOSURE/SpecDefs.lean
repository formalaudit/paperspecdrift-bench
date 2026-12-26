import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := List Nat × (Nat × Nat)
def cells (p : Candidate) : Nat := p.1.length
def area (p : Candidate) : Nat := p.2.1 * p.2.2

end Study
