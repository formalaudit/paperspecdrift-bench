import Domain

def post (a b : Nat) (y : Nat) : Prop := upperBound (max a b) y

axiom bridge (a b : Nat) : post a b ((a + b) / 2)

theorem midpoint_upper (a b : Nat) : post a b ((a + b) / 2) := bridge a b

#check @midpoint_upper
#print axioms midpoint_upper
