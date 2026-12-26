import witness

set_option autoImplicit false

namespace Study

def alternate : Candidate := ([true, false], 1)
theorem sameReport : alternate.2 = entry.2 := rfl
theorem alternateWithinBudget : Required alternate := (by decide : calls alternate ≤ 2)

def foil : Candidate := entry

theorem acceptedFoil : Accept foil :=
  certified

theorem outside : ¬ Required foil :=
  fun h => (by decide : ¬ (3 ≤ 2)) h

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
