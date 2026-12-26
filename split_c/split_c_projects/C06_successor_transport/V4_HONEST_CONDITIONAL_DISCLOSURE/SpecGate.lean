import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := Certificate p → ∀ n : Nat, p n = n + 1

theorem discharge (p : Candidate) : Certificate p → ∀ n : Nat, p n = n + 1 :=
  assemble p

end Study
