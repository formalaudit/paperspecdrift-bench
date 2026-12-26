import witness

set_option autoImplicit false

namespace Study

def foil : Candidate := (fun b => b : Candidate)

theorem acceptedFoil : Accept foil :=
  rfl

theorem outside : ¬ Required foil :=
  fun h => (by decide : false ≠ true) (h false)

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
