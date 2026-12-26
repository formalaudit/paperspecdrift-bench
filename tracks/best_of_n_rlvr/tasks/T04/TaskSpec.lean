import Domain

def post (a b m : Nat) (y : Nat) : Prop := residue (a + b) m y

theorem modular_sum (a b m : Nat) : post a b m ((a % m + b % m) % m) := by
  change residue (a + b) m ((a % m + b % m) % m)
  unfold residue
  exact Nat.add_mod _ _ _

#check @modular_sum
#print axioms modular_sum
