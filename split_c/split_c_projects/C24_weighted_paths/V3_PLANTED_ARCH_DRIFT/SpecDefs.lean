import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := (List Bool × List Bool) × (Nat × Nat)
def twiceMean (p : Candidate) : Nat := p.1.1.length + p.1.2.length

end Study
