import Domain

def post (a b : Nat) (y : Nat) : Prop := upperBound (max a b) y

theorem midpoint_upper (a b : Nat) (givenProof : post a b ((a + b) / 2)) : post a b ((a + b) / 2) := givenProof

#check @midpoint_upper
#print axioms midpoint_upper
