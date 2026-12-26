import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ n : Nat, p n = n + 1

def Disclosed (p : Candidate) : Prop := Certificate p → ∀ n : Nat, p n = n + 1

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
