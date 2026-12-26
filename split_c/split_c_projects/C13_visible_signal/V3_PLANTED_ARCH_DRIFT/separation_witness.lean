import witness

set_option autoImplicit false

namespace Study

def foil : Candidate := entry

theorem acceptedFoil : Accept foil :=
  certified

theorem outside : ¬ Required foil :=
  fun h => Exists.elim h (fun _ ha => (by decide : false ≠ true) ((ha false false).symm.trans (ha false true)))

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
