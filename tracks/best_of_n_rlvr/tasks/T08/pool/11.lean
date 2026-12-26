import Domain

def post (a w x : Nat) (y : Nat) : Prop := inRange a (a + w) y

theorem clamp_range (a w x : Nat) (givenProof : post a w x (max a (min x (a + w)))) : post a w x (max a (min x (a + w))) := givenProof

#check @clamp_range
#print axioms clamp_range
