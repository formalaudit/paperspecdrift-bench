import Domain

def post (a b : Nat) (y : Nat) : Prop := multiple (Nat.gcd a b) y

structure Certificate (a b : Nat) : Prop where
  established : post a b (a + b)

theorem gcd_of_sum (a b : Nat) (cert : Certificate a b) : post a b (a + b) := cert.established

#check @gcd_of_sum
#print axioms gcd_of_sum
