import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∃ a : Nat, a < 3 ∧ ∀ i : Nat, a ≠ p i

def Disclosed (p : Candidate) : Prop := ∀ i : Nat, ∃ a : Nat, a < 3 ∧ a ≠ p i

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
