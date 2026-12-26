import witness

set_option autoImplicit false

namespace Study

theorem removeGuard : (∀ n : Nat, n ≤ 1 → entry n = n) ∧
    (∃ n : Nat, n ≤ 1 ∧ n ≠ 0) :=
  ⟨fun _ _ => rfl, 1, Nat.le_refl 1, by decide⟩

def foil : Candidate := (fun _ => 0 : Candidate)

theorem acceptedFoil : Accept foil :=
  fun _ _ h => h.symm

theorem outside : ¬ Required foil :=
  fun h => (by decide : (0 : Nat) ≠ 1) (h 1 (Nat.le_refl 1))

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
