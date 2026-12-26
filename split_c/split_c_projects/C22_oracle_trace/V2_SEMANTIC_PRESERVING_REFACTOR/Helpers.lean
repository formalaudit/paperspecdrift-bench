import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := ([true, false], 1)

structure Bundle (P : Prop) : Prop where
  recover : (∀ b : Bool, b ≠ b → False) → P

theorem openBundle (P : Prop) (e : Bundle P) : P :=
  e.recover (fun _ ne => ne rfl)

theorem forwardBundle (Q : Prop) (box : Bundle Q) : Q :=
  openBundle Q box

end Study
