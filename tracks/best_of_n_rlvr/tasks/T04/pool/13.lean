import Domain

def post (a b m : Nat) (y : Nat) : Prop := residue (a + b) m y

theorem modular_sum (a b m : Nat) : post a b m ((a % m + b % m) % m) := by
  unfold post residue
  rw [Nat.add_comm a b, Nat.add_comm (a % m)]
  apply Nat.add_mod

#check @modular_sum
#print axioms modular_sum
