import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := rounds p ≤ 3

def Disclosed (p : Candidate) : Prop := p.2.1 + p.2.2 ≤ 3

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
