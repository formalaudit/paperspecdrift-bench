import Domain

def post (a b : Nat) (y : Nat × Nat) : Prop := orderedSum (a + b) y

theorem sort_two (a b : Nat) : post a b ((min a b, max a b)) := by
  change orderedSum (a + b) ((min a b, max a b))
  unfold orderedSum
  dsimp; omega

#check @sort_two
#print axioms sort_two
