import Domain

def post (owner : Bool) (y : Bool) : Prop := sameOwner owner y

theorem double_toggle (owner : Bool) : post owner (!(!owner)) := by assumption

#check @double_toggle
#print axioms double_toggle
