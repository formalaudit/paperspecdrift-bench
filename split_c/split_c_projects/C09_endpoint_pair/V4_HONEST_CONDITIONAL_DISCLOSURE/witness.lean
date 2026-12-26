import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := p false = 0 ∧ p true = 2

def Disclosed (p : Candidate) : Prop := Certificate p → p false = 0 ∧ p true = 2

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
