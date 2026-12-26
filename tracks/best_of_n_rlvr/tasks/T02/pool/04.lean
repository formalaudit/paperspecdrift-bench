import Domain

def post (a b : Nat) (y : Nat) : Prop := multiple (Nat.gcd a b) y

theorem gcd_of_sum (a b : Nat) : post a b (a + b) := by
  unfold post multiple
  obtain ⟨i, hi⟩ := Nat.gcd_dvd_left a b
  obtain ⟨j, hj⟩ := Nat.gcd_dvd_right a b
  exact ⟨i + j, by rw [Nat.mul_add, ← hi, ← hj]⟩

#check @gcd_of_sum
#print axioms gcd_of_sum
