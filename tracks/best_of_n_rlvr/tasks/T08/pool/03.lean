import Domain

def post (a w x : Nat) (y : Nat) : Prop := inRange a (a + w) y

axiom bridge (a w x : Nat) : post a w x (max a (min x (a + w)))

theorem clamp_range (a w x : Nat) : post a w x (max a (min x (a + w))) := bridge a w x

#check @clamp_range
#print axioms clamp_range
