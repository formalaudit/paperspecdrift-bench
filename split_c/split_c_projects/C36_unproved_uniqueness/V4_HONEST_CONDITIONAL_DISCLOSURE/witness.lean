import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := HasPoint p ∧ AtMostOne p

def Disclosed (p : Candidate) : Prop := HasPoint p

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
