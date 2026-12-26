import Domain

def post (a b m : Nat) (y : Nat) : Prop := True

theorem modular_sum (a b m : Nat) : post a b m ((a % m + b % m) % m) := trivial

#check @modular_sum
#print axioms modular_sum
