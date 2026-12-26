import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := Nonempty (Edge p) ∧ (Edge p → false ≠ p)

def Disclosed (p : Candidate) : Prop := Edge p → false ≠ p

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
