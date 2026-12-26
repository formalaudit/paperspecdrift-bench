import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := Nonempty (Chart p Bool) ∧ (Chart p Bool → (∃ c : Bool, p = true → ∀ x : Bool, x = c))

theorem scopeCheck : Required entry ∧ (∀ x : Candidate, Accept x → Required x) :=
  ⟨certified, fun _ h => h⟩

end Study
