import Domain

def post (a b : Nat) (y : Nat × Nat) : Prop := orderedSum (a + b) y

theorem sort_two (a b : Nat) : post a b ((min a b, max a b)) := by
  unfold post orderedSum
  constructor
  · exact Nat.le_trans (Nat.min_le_left _ _) (Nat.le_max_left _ _)
  · dsimp; omega

#check @sort_two
#print axioms sort_two
