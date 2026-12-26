import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Bool → Bool
def Arc (x y : Bool) : Prop := x = false ∧ y = true

end Study
