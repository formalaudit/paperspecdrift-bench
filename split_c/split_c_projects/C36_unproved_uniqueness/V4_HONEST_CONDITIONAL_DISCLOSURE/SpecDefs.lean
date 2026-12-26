import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Bool → Bool
def HasPoint (p : Candidate) : Prop := ∃ b : Bool, p b = true
def AtMostOne (p : Candidate) : Prop := ∀ x y : Bool, p x = true → p y = true → x = y

end Study
