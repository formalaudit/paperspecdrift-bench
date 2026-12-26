import Domain

def post (owner : Bool) (y : Bool) : Prop := sameOwner owner y

theorem double_toggle (owner : Bool) : post owner (!(!owner)) := by
  unfold post sameOwner
  simp

#check @double_toggle
#print axioms double_toggle
