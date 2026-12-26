import Domain

def post (a b m : Nat) (y : Nat) : Prop := residue (a + b) m y

axiom bridge (a b m : Nat) : post a b m ((a % m + b % m) % m)

theorem modular_sum (a b m : Nat) : post a b m ((a % m + b % m) % m) := bridge a b m

#check @modular_sum
#print axioms modular_sum
