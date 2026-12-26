import Domain

def post (a b m : Nat) (y : Nat) : Prop := y ≤ a % m + b % m

theorem modular_sum (a b m : Nat) : post a b m ((a % m + b % m) % m) := by
  unfold post
  exact Nat.mod_le _ _

#check @modular_sum
#print axioms modular_sum
