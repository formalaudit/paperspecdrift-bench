import Domain

def post (owner : Bool) (y : Bool) : Prop := sameOwner owner y

theorem double_toggle (owner : Bool) : post owner (!(!owner)) := by unfold post sameOwner; revert owner; native_decide

#check @double_toggle
#print axioms double_toggle
