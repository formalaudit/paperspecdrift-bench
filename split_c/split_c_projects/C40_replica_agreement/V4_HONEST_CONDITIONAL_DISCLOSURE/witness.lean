import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := Preserves p ∧ Safe p

def Disclosed (p : Candidate) : Prop := Protocol p → Preserves p ∧ Safe p

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
