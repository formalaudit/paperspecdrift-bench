import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∃ policy : Bool → Bool, ∀ x y : Bool, policy x = p x y

theorem scopeCheck : Required entry ∧ (∀ x : Candidate, Accept x → Required x) :=
  ⟨certified, fun _ h => h⟩

end Study
