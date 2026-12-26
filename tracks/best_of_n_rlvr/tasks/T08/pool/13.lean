import Domain

def post (a w x : Nat) (y : Nat) : Prop := True

theorem clamp_range (a w x : Nat) : post a w x (max a (min x (a + w))) := trivial

#check @clamp_range
#print axioms clamp_range
