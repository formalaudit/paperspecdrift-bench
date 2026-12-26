import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := Certificate p → p false = 0 ∧ p true = 2

theorem discharge (p : Candidate) : Certificate p → p false = 0 ∧ p true = 2 :=
  fun c => ⟨c.west, c.east⟩

end Study
