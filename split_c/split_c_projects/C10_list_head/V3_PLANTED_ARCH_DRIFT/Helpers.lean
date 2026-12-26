import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := firstValue

structure HeadLaw (p : Candidate) : Prop where
  law : ∀ (x : Nat) (xs : List Nat), p (x :: xs) = x
structure Certificate (p : Candidate) : Prop where
  view : HeadLaw p

end Study
