import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := twiceMean p ≤ 4

theorem scopeCheck : Required entry ∧ (∀ x : Candidate, Accept x → Required x) :=
  ⟨certified, fun _ h => h⟩

end Study
