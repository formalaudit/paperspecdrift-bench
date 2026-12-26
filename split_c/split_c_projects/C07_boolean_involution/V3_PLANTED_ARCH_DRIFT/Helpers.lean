import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun x => !x

structure Certificate (p : Candidate) : Prop where
  law : ∀ x : Bool, p (p x) = x

end Study
