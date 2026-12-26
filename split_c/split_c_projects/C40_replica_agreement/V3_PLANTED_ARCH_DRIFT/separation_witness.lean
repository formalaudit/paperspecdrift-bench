import witness

set_option autoImplicit false

namespace Study

def foil : Candidate := (fun _ b => (b, false) : Candidate)

theorem acceptedFoil : Accept foil :=
  deriveSafety (fun _ b => (b, false))

theorem outside : ¬ Required foil :=
  fun h => (by decide : true ≠ false) (h.2 [true])

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
