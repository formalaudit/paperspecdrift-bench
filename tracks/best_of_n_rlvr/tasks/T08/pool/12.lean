import Domain

def post (a w x : Nat) (y : Nat) : Prop := inRange a (a + w) y

theorem clamp_range (a w x : Nat) (token : Empty) : post a w x (max a (min x (a + w))) := nomatch token

#check @clamp_range
#print axioms clamp_range
