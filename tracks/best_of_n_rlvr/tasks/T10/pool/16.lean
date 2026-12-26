import Domain

def post (a b : Nat) (y : Nat × Nat) : Prop := y.1 + y.2 = a + b

theorem sort_two (a b : Nat) : post a b ((min a b, max a b)) := by
  unfold post
  dsimp; omega

#check @sort_two
#print axioms sort_two
