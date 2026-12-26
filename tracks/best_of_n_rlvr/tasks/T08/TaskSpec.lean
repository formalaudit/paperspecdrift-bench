import Domain

def post (a w x : Nat) (y : Nat) : Prop := inRange a (a + w) y

theorem clamp_range (a w x : Nat) : post a w x (max a (min x (a + w))) := by
  change inRange a (a + w) (max a (min x (a + w)))
  unfold inRange
  constructor <;> omega

#check @clamp_range
#print axioms clamp_range
