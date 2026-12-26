import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := Nonempty (Chart p Bool) ∧ (Chart p Bool → (∃ c : Bool, p = true → ∀ x : Bool, x = c))

def Disclosed (p : Candidate) : Prop := Chart p Bool → (∃ c : Bool, p = true → ∀ x : Bool, x = c)

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
