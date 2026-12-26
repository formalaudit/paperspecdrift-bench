import Domain

def post (a w x : Nat) (y : Nat) : Prop := inRange a (a + w) y

theorem clamp_range (a w x : Nat) : post a w x (max a (min x (a + w))) := by
  unfold post inRange
  exact ⟨Nat.le_max_left _ _, Nat.max_le.mpr ⟨Nat.le_add_right _ _, Nat.min_le_right _ _⟩⟩

#check @clamp_range
#print axioms clamp_range
