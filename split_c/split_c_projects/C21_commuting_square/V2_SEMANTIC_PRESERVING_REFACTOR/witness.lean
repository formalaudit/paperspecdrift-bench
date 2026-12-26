import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := p.1 false = false ∧ Commutes p

theorem scopeCheck : Required entry ∧ (∀ x : Candidate, Accept x → Required x) :=
  ⟨certified, fun _ h => h⟩

end Study
