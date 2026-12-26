import Domain

def post (a b : Nat) (y : Nat) : Prop := multiple (Nat.gcd a b) y

theorem gcd_of_sum (a b : Nat) : post a b (a + b) := by
  change multiple (Nat.gcd a b) (a + b)
  unfold multiple
  exact Nat.dvd_add (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_right _ _)

#check @gcd_of_sum
#print axioms gcd_of_sum
