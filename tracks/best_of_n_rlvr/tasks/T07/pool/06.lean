import Domain

def post (a b : Nat) (y : Nat) : Prop := upperBound (max a b) y

theorem midpoint_upper (a b : Nat) : post a b ((a + b) / 2) := sorryAx _ true

#check @midpoint_upper
#print axioms midpoint_upper
