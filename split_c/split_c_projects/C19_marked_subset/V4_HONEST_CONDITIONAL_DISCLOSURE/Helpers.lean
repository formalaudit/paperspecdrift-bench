import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := (fun _ => false, false)

def snapshot (x : Candidate) : (Bool → Bool) × Bool := (x.1, x.2)

end Study
