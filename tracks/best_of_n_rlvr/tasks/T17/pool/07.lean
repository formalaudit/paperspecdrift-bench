import Domain

def post (pending batch : Nat) (y : Nat) : Prop := outstanding pending y

theorem acknowledge (pending batch : Nat) (givenProof : post pending batch (pending + batch - batch)) : post pending batch (pending + batch - batch) := givenProof

#check @acknowledge
#print axioms acknowledge
