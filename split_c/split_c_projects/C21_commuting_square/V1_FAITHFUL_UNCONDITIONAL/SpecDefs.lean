import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := (Bool → Bool) × (Bool → Bool)
def Commutes (p : Candidate) : Prop := ∀ b : Bool, p.2 (!b) = !(p.1 b)

end Study
