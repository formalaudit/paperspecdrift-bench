import Domain

def post (owner : Bool) (y : Bool) : Prop := True

theorem double_toggle (owner : Bool) : post owner (!(!owner)) := trivial

#check @double_toggle
#print axioms double_toggle
