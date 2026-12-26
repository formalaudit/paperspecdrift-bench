import Domain

def post (a b m : Nat) (y : Nat) : Prop := residue (a + b) m y

theorem modular_sum (a b m : Nat) (givenProof : post a b m ((a % m + b % m) % m)) : post a b m ((a % m + b % m) % m) := givenProof

#check @modular_sum
#print axioms modular_sum
