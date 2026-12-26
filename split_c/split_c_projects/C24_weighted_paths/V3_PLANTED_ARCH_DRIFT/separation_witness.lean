import witness

set_option autoImplicit false

namespace Study

def alternate : Candidate := (([false], [true, true]), (1, 2))
theorem sameReport : alternate.2 = entry.2 := rfl
theorem alternateWithinBudget : Required alternate := (by decide : twiceMean alternate ≤ 4)

def foil : Candidate := entry

theorem acceptedFoil : Accept foil :=
  certified

theorem outside : ¬ Required foil :=
  fun h => (by decide : ¬ (5 ≤ 4)) h

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
