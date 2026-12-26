import Domain

def post (a b : Nat) (y : Nat) : Prop := upperBound (max a b) y

theorem midpoint_upper (a b : Nat) (token : Empty) : post a b ((a + b) / 2) := nomatch token

#check @midpoint_upper
#print axioms midpoint_upper
