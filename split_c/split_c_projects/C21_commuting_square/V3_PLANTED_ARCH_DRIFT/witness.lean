import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := p.1 false = false ∧ Commutes p

def Disclosed (p : Candidate) : Prop := p.1 false = false

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
