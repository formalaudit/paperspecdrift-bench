import witness

set_option autoImplicit false

namespace Study

theorem emptyGuard : ¬ (∃ x y : Bool, Ready x y) := by
  intro h
  obtain ⟨x, y, hxy⟩ := h
  exact hxy.2 hxy.1

def foil : Candidate := entry

theorem acceptedFoil : Accept foil :=
  certified

theorem outside : ¬ Required foil :=
  fun h => (by decide : false ≠ true) (h false true rfl)

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
