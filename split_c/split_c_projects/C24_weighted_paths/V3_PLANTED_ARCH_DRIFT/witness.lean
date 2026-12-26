import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := twiceMean p ≤ 4

def Disclosed (p : Candidate) : Prop := p.2.1 + p.2.2 ≤ 4

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
