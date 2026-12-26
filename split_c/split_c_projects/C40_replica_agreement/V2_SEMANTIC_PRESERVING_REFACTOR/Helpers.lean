import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun _ b => (b, b)

theorem alongRun (f : Candidate) (h : Preserves f) (s : State) (hs : Agree s)
    (xs : List Bool) : Agree (runFrom f s xs) := by
  induction xs generalizing s with
  | nil => exact hs
  | cons b tail ih => exact ih (f s b) (h s b hs)

structure Bundle (P : Prop) : Prop where
  recover : (([] : List Nat).length = 0) → P

theorem openBundle (P : Prop) (e : Bundle P) : P :=
  e.recover rfl

theorem forwardBundle (Q : Prop) (box : Bundle Q) : Q :=
  openBundle Q box

end Study
