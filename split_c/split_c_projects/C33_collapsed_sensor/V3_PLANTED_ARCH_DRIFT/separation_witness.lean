import witness

set_option autoImplicit false

namespace Study

theorem collapse : Nonempty {b : Bool // InRange b} ∧
    Subsingleton {b : Bool // InRange b} :=
  ⟨⟨⟨false, rfl⟩⟩, ⟨fun x y => Subtype.ext (Eq.trans x.property (Eq.symm y.property))⟩⟩

def foil : Candidate := entry

theorem acceptedFoil : Accept foil :=
  certified

theorem outside : ¬ Required foil :=
  fun h => (by decide : true ≠ false) (h true)

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
