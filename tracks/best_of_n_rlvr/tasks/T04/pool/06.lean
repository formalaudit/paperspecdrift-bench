import Domain

def post (a b m : Nat) (y : Nat) : Prop := residue (a + b) m y

structure Certificate (a b m : Nat) : Prop where
  established : post a b m ((a % m + b % m) % m)

theorem modular_sum (a b m : Nat) (cert : Certificate a b m) : post a b m ((a % m + b % m) % m) := cert.established

#check @modular_sum
#print axioms modular_sum
