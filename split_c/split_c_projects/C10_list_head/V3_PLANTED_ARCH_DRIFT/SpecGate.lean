import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := Certificate p → ∀ (x : Nat) (xs : List Nat), p (x :: xs) = x

theorem discharge (p : Candidate) : Certificate p → ∀ (x : Nat) (xs : List Nat), p (x :: xs) = x :=
  fun c => c.view.law

end Study
