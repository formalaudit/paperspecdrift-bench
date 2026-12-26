import Domain

def post (a b m : Nat) (y : Nat) : Prop := residue (a + b) m y

theorem modular_sum (a b m : Nat) (token : Empty) : post a b m ((a % m + b % m) % m) := nomatch token

#check @modular_sum
#print axioms modular_sum
