import witness

set_option autoImplicit false

namespace Study

def foil : Candidate := (fun _ => 1 : Candidate)

theorem acceptedFoil : Accept foil :=
  discharge (fun _ => 1 : Candidate)

theorem outside : ¬ Required foil :=
  fun h => Exists.elim h (fun _ hx => (by decide : (1 : Nat) ≠ 0) hx.2)

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
