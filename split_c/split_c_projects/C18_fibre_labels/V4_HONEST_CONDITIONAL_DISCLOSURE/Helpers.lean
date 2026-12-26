import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun _ => false

def AtPoint (f : Candidate) (_x : Bool) : Prop := f false = false

end Study
