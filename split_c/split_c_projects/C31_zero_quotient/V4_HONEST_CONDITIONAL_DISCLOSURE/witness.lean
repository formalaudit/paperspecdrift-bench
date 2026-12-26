import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ n : Nat, p n = normalized n

def Disclosed (p : Candidate) : Prop := ∀ n : Nat, n ≠ 0 → p n = normalized n

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
