import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := p false = 0 ∧ p true = 2

theorem scopeCheck : Required entry ∧ (∀ x : Candidate, Accept x → Required x) :=
  ⟨certified, fun _ h => h⟩

end Study
