import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∃ a : Nat, a < 3 ∧ ∀ i : Nat, a ≠ p i

theorem scopeCheck : Required entry ∧ (∀ x : Candidate, Accept x → Required x) :=
  ⟨certified, fun _ h => h⟩

end Study
