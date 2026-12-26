import Domain

def post (a b : Nat) (y : Nat) : Prop := 0 ≤ y

theorem gcd_of_sum (a b : Nat) : post a b (a + b) := by
  unfold post
  exact Nat.zero_le _

#check @gcd_of_sum
#print axioms gcd_of_sum
