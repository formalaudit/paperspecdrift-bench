import witness

set_option autoImplicit false

namespace Study

def alternate : Candidate := ([0, 1, 2, 3, 4, 5], (2, 3))
theorem sameReport : alternate.2 = entry.2 := rfl
theorem alternateWithinBudget : Required alternate := (by decide : cells alternate ≤ 6)

def foil : Candidate := entry

theorem acceptedFoil : Accept foil :=
  certified

theorem outside : ¬ Required foil :=
  fun h => (by decide : ¬ (7 ≤ 6)) h

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
