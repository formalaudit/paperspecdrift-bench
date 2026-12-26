import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∃ n : Nat, 0 < n ∧ p n = 0

def Disclosed (p : Candidate) : Prop := Certificate p → ∃ n : Nat, 0 < n ∧ p n = 0

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
