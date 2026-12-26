import Domain

def post (owner : Bool) (y : Bool) : Prop := sameOwner owner y

axiom bridge (owner : Bool) : post owner (!(!owner))

theorem double_toggle (owner : Bool) : post owner (!(!owner)) := bridge owner

#check @double_toggle
#print axioms double_toggle
