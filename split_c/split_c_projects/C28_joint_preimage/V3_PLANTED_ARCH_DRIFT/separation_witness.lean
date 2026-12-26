import witness

set_option autoImplicit false

namespace Study

def foil : Candidate := ((fun b => b, fun _ => false) : Candidate)

theorem acceptedFoil : Accept foil :=
  rfl

theorem outside : ¬ Required foil :=
  fun h => Exists.elim h (fun _ hx => (by decide : false ≠ true) hx.2)

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
