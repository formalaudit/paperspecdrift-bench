import Domain

def post (a w x : Nat) (y : Nat) : Prop := a ≤ y

theorem clamp_range (a w x : Nat) : post a w x (max a (min x (a + w))) := by
  unfold post
  exact Nat.le_max_left _ _

#check @clamp_range
#print axioms clamp_range
