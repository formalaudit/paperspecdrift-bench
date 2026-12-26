import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun x => if x then 2 else 0

structure Certificate (p : Candidate) : Prop where
  west : p false = 0
  east : p true = 2

end Study
