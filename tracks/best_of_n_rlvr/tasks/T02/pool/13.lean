import Domain

def post (a b : Nat) (y : Nat) : Prop := multiple (Nat.gcd a b) y

theorem gcd_of_sum (a b : Nat) (givenProof : post a b (a + b)) : post a b (a + b) := givenProof

#check @gcd_of_sum
#print axioms gcd_of_sum
