import Domain

def post (a b : Nat) (y : Nat × Nat) : Prop := orderedSum (a + b) y

theorem sort_two (a b : Nat) : post a b ((min a b, max a b)) := by
  unfold post orderedSum
  simp only [Nat.min_def, Nat.max_def]; split <;> omega

#check @sort_two
#print axioms sort_two
