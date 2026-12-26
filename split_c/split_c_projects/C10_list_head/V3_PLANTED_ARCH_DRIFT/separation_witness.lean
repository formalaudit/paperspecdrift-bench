import witness

set_option autoImplicit false

namespace Study

def foil : Candidate := (fun _ => 0 : Candidate)

theorem acceptedFoil : Accept foil :=
  discharge (fun _ => 0 : Candidate)

theorem outside : ¬ Required foil :=
  fun h => (by decide : (0 : Nat) ≠ 1) (h 1 [])

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
