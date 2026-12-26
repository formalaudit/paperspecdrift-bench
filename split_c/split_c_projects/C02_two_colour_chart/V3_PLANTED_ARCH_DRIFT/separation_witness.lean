import witness

set_option autoImplicit false

namespace Study

theorem noInstance : ¬ Nonempty (Chart entry Bool) := by
  intro h
  obtain ⟨a⟩ := h
  exact (by decide : false ≠ true) ((a.pin rfl false).trans (a.pin rfl true).symm)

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
