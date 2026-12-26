import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ (x : Nat) (xs : List Nat), p (x :: xs) = x

theorem scopeCheck : Required entry ∧ (∀ x : Candidate, Accept x → Required x) :=
  ⟨certified, fun _ h => h⟩

end Study
