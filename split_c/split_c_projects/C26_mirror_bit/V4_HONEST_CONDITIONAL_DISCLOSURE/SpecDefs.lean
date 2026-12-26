import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Bool → Bool
def Statement (p : Candidate) : Prop := ∀ b : Bool, p b = !b

end Study
