import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun _ _ => true

def Ready (a b : Bool) : Prop := (a = b) ∧ (a ≠ b)

end Study
