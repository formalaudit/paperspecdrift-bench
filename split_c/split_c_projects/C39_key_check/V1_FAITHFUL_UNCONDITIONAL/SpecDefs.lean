import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Bool → Bool → Bool
def Granted (p : Candidate) (x y : Bool) : Prop := p x y = true

end Study
