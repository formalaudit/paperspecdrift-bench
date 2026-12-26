import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := cells p ≤ 6

def Disclosed (p : Candidate) : Prop := area p ≤ 6

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
