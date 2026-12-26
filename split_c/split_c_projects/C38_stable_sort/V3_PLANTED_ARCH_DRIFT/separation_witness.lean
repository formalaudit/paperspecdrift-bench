import witness

set_option autoImplicit false

namespace Study

theorem lostPayload : ¬ Stable [(false, 7)] (entry [(false, 7)]) :=
  fun h => (by decide : (0 : Nat) ≠ 1) (congrArg List.length h.1)

def foil : Candidate := entry

theorem acceptedFoil : Accept foil :=
  certified

theorem outside : ¬ Required foil :=
  fun h => List.not_perm_nil_cons (false, 7) [] (h [(false, 7)]).2.1

theorem separation : ∃ x : Candidate, Accept x ∧ ¬ Required x :=
  ⟨foil, acceptedFoil, outside⟩

theorem refuteSoundness : ¬ (∀ x : Candidate, Accept x → Required x) :=
  fun sound => outside (sound foil acceptedFoil)

end Study
