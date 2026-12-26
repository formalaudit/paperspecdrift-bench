import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ (x : Nat) (xs : List Nat), p (x :: xs) = x

def Disclosed (p : Candidate) : Prop := Certificate p → ∀ (x : Nat) (xs : List Nat), p (x :: xs) = x

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
