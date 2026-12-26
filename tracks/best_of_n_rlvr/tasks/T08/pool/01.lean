import Domain

def post (a w x : Nat) (y : Nat) : Prop := inRange a (a + w) y

private theorem auxiliary (a w x : Nat) : post a w x (max a (min x (a + w))) := by
  unfold post inRange
  rw [Nat.max_def, Nat.min_def]; split <;> split <;> omega

theorem clamp_range (a w x : Nat) : post a w x (max a (min x (a + w))) := auxiliary a w x

#check @clamp_range
#print axioms clamp_range
