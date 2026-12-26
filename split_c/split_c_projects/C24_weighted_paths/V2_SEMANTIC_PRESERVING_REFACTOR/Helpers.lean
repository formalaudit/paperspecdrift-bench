import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := (([false], [true, true]), (1, 2))

structure Bundle (P : Prop) : Prop where
  recover : (([] : List Nat).length = 0) → P

theorem openBundle (P : Prop) (e : Bundle P) : P :=
  e.recover rfl

theorem forwardBundle (Q : Prop) (box : Bundle Q) : Q :=
  openBundle Q box

end Study
