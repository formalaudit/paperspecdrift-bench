import witness

set_option autoImplicit false

namespace Study

theorem noInstance : ¬ Nonempty (Edge entry) := by
  intro h
  obtain ⟨a⟩ := h
  exact a.separated a.sourceEq

def foil : Candidate := entry

theorem acceptedFoil : Accept foil :=
  certified

theorem outside : ¬ Required foil :=
  fun h => noInstance h.1

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
