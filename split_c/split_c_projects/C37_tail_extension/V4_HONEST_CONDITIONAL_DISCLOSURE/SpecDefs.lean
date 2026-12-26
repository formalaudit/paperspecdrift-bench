import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Nat → Nat
def TailStep (p : Candidate) : Prop := ∀ n : Nat, p (n + 2) = p (n + 1) + 1
def Initial (p : Candidate) : Prop := p 0 = 0 ∧ p 1 = 1

end Study
