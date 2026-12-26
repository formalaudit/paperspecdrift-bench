import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := Large p ∧ Built p ∧ Minimum p 0

def Disclosed (p : Candidate) : Prop := Large p ∧ Built p

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
