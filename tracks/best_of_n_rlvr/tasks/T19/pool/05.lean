import Domain

def post (owner : Bool) (y : Bool) : Prop := sameOwner owner y

theorem double_toggle (owner : Bool) (givenProof : post owner (!(!owner))) : post owner (!(!owner)) := givenProof

#check @double_toggle
#print axioms double_toggle
