import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun _ b => (b, b)

theorem alongRun (f : Candidate) (h : Preserves f) (s : State) (hs : Agree s)
    (xs : List Bool) : Agree (runFrom f s xs) := by
  induction xs generalizing s with
  | nil => exact hs
  | cons b tail ih => exact ih (f s b) (h s b hs)

structure Protocol (f : Candidate) : Prop where
  stepLaw : Preserves f

end Study
