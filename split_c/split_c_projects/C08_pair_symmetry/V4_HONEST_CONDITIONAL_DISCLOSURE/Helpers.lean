import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := Nat.add

structure Certificate (p : Candidate) : Prop where
  flip : ∀ x y : Nat, p y x = p x y

end Study
