import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := (Bool → Bool) × Bool
def Marked (p : Candidate) : Prop := p.1 p.2 = true

end Study
