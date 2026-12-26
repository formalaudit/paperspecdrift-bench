import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := Certificate p → ∃ n : Nat, 0 < n ∧ p n = 0

theorem discharge (p : Candidate) : Certificate p → ∃ n : Nat, 0 < n ∧ p n = 0 :=
  fun c => ⟨c.index, c.positive, c.zeroAt⟩

end Study
