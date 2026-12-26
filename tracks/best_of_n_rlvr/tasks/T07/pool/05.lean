import Domain

def post (a b : Nat) (y : Nat) : Prop := y ≤ a + b

theorem midpoint_upper (a b : Nat) : post a b ((a + b) / 2) := by
  unfold post
  exact Nat.div_le_self _ _

#check @midpoint_upper
#print axioms midpoint_upper
