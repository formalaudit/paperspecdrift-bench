import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun _ _ => 1

theorem diagonalConflict : ¬ (∀ t r : Nat, maskValue t r = 1) :=
  fun h => (by decide : (0 : Nat) ≠ 1) (h 0 0)

end Study
