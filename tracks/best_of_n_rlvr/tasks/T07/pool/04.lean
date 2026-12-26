import Domain

def post (a b : Nat) (y : Nat) : Prop := upperBound (max a b) y

theorem midpoint_upper (a b : Nat) : post a b ((a + b) / 2) := by
  unfold post upperBound
  have ha := Nat.le_max_left a b
  have hb := Nat.le_max_right a b
  omega

#check @midpoint_upper
#print axioms midpoint_upper
