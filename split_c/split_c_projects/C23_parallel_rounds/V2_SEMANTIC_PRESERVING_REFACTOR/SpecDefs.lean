import Init

set_option autoImplicit false

namespace Study

abbrev RoundData := Bool × List Bool
abbrev Candidate := List RoundData × (Nat × Nat)
def rounds (p : Candidate) : Nat := p.1.length

end Study
