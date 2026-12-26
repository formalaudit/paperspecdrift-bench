import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Nat → Bool
def cost : Nat → Bool → Nat
  | 0, b => if b then 19 else 18
  | n + 1, _ => n + 20
def Minimum (p : Candidate) (n : Nat) : Prop := ∀ b : Bool, cost n (p n) ≤ cost n b
def Large (p : Candidate) : Prop := ∀ n : Nat, Minimum p (n + 1)
def Built (p : Candidate) : Prop := cost 0 (p 0) ≤ 19

end Study
