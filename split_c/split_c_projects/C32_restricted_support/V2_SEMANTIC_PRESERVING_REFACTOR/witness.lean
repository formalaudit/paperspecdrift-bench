import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ n : Nat, n ≤ 1 → p n = n

theorem scopeCheck : Required entry ∧ (∀ x : Candidate, Accept x → Required x) :=
  ⟨certified, fun _ h => h⟩

end Study
