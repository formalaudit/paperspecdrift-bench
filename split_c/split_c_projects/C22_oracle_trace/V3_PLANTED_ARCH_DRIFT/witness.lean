import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := calls p ≤ 2

def Disclosed (p : Candidate) : Prop := p.2 + 1 ≤ 2

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
