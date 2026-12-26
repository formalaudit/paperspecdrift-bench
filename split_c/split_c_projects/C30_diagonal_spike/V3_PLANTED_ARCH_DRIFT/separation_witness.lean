import witness

set_option autoImplicit false

namespace Study

theorem emptyGuard : ¬ (∀ t r : Nat, maskValue t r = 1) :=
  diagonalConflict

def foil : Candidate := entry

theorem acceptedFoil : Accept foil :=
  certified

theorem outside : ¬ Required foil :=
  fun h => (by decide : (1 : Nat) ≠ 0) (h 0)

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
