import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := Certificate p → ∀ x y : Nat, p x y = p y x

theorem discharge (p : Candidate) : Certificate p → ∀ x y : Nat, p x y = p y x :=
  fun c x y => (c.flip x y).symm

end Study
