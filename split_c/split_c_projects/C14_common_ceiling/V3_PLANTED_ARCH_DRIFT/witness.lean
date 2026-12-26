import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∃ k : Nat, ∀ n : Nat, p n ≤ k

def Disclosed (p : Candidate) : Prop := ∀ n : Nat, ∃ k : Nat, p n ≤ k

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
