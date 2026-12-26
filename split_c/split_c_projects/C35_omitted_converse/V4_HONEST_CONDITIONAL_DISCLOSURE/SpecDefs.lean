import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Bool → Bool
def ForwardLaw (p : Candidate) : Prop := ∀ b : Bool, b = true → p b = true
def ConverseLaw (p : Candidate) : Prop := ∀ b : Bool, p b = true → b = true

end Study
