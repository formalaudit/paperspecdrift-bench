import Domain

def post (owner : Bool) (y : Bool) : Prop := sameOwner owner y

private theorem auxiliary (owner : Bool) : post owner (!(!owner)) := by
  unfold post sameOwner
  cases owner <;> rfl

theorem double_toggle (owner : Bool) : post owner (!(!owner)) := auxiliary owner

#check @double_toggle
#print axioms double_toggle
