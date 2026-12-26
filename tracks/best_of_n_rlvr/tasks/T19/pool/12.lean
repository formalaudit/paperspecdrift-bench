import Domain

def post (owner : Bool) (y : Bool) : Prop := sameOwner owner y

theorem double_toggle (owner : Bool) (token : Empty) : post owner (!(!owner)) := nomatch token

#check @double_toggle
#print axioms double_toggle
