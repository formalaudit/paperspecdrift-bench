import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun xs => xs.length

def Quoted (f : Candidate) : Prop := ∀ ys : List Bool, f (false :: ys) = f ys + 1

end Study
