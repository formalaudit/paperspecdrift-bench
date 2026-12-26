import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := (Bool → Bool) × (Bool → Bool)
def Statement (p : Candidate) : Prop := ∃ x : Bool, p.1 x = true ∧ p.2 x = true

end Study
