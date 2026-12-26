import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Nat → Nat
def Statement (p : Candidate) : Prop := p 0 = 0

end Study
