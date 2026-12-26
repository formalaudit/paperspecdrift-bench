import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := ([0, 1, 2, 3, 4, 5], (2, 3))

structure Bundle (P : Prop) : Prop where
  recover : (Fin 0 → False) → P

theorem openBundle (P : Prop) (e : Bundle P) : P :=
  e.recover (fun j => Fin.elim0 j)

theorem forwardBundle (Q : Prop) (box : Bundle Q) : Q :=
  openBundle Q box

end Study
