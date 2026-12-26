import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ b : Bool, p b = !b

theorem scopeCheck : Required entry ∧ (∀ x : Candidate, Accept x → Required x) :=
  ⟨certified, fun _ h => h⟩

end Study
