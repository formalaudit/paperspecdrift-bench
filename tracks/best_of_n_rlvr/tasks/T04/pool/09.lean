import Domain

def post (a b m : Nat) (y : Nat) : Prop := residue (a + b) m y

theorem modular_sum (a b m : Nat) : post a b m ((a % m + b % m) % m) := by
  unfold post residue
  rw [Nat.add_mod a b m]

#check @modular_sum
#print axioms modular_sum
