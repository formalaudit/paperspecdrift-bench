import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := calls p ≤ 2

theorem scopeCheck : Required entry ∧ (∀ x : Candidate, Accept x → Required x) :=
  ⟨certified, fun _ h => h⟩

end Study
