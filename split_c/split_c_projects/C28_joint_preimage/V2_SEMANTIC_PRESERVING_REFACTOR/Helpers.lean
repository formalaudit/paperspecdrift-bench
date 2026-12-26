import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := (fun b => b, fun _ => true)

structure Bundle (P : Prop) : Prop where
  recover : (([] : List Nat).length = 0) → P

theorem openBundle (P : Prop) (e : Bundle P) : P :=
  e.recover rfl

theorem forwardBundle (Q : Prop) (box : Bundle Q) : Q :=
  openBundle Q box

end Study
