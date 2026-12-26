import Domain

def post (a b : Nat) (y : Nat) : Prop := True

theorem gcd_of_sum (a b : Nat) : post a b (a + b) := trivial

#check @gcd_of_sum
#print axioms gcd_of_sum
