import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun n => n - 1

structure Certificate (p : Candidate) where
  index : Nat
  positive : 0 < index
  zeroAt : p index = 0

end Study
