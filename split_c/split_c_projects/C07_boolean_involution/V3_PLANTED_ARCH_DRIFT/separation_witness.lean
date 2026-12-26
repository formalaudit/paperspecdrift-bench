import witness

set_option autoImplicit false

namespace Study

def foil : Candidate := (fun _ => true : Candidate)

theorem acceptedFoil : Accept foil :=
  discharge (fun _ => true : Candidate)

theorem outside : ¬ Required foil :=
  fun h => (by decide : true ≠ false) (h false)

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
