import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := Certificate p → ∀ x : Bool, p (p x) = x

theorem discharge (p : Candidate) : Certificate p → ∀ x : Bool, p (p x) = x :=
  fun c => c.law

end Study
