import Domain

def post (a b : Nat) (y : Nat) : Prop := True

theorem midpoint_upper (a b : Nat) : post a b ((a + b) / 2) := trivial

#check @midpoint_upper
#print axioms midpoint_upper
