import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun x y => decide (x = y)

structure Bundle (P : Prop) : Prop where
  recover : (∀ n : Nat, 0 + n = n) → P

theorem openBundle (P : Prop) (e : Bundle P) : P :=
  e.recover Nat.zero_add

theorem forwardBundle (Q : Prop) (box : Bundle Q) : Q :=
  openBundle Q box

end Study
