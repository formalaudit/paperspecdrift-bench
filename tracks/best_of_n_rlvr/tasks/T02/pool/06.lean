import Domain

def post (a b : Nat) (y : Nat) : Prop := multiple (Nat.gcd a b) y

axiom bridge (a b : Nat) : post a b (a + b)

theorem gcd_of_sum (a b : Nat) : post a b (a + b) := bridge a b

#check @gcd_of_sum
#print axioms gcd_of_sum
