import Domain

def post (a b : Nat) (y : Nat) : Prop := multiple (Nat.gcd a b) y

theorem gcd_of_sum (a b : Nat) : post a b (a + b) := by
  unfold post multiple
  decide

#check @gcd_of_sum
#print axioms gcd_of_sum
