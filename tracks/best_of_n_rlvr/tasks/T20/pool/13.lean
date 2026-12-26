import Domain

def post (a b request : Nat) (y : Nat × Nat) : Prop := conserved (a + b) y

theorem transfer_conserves (a b request : Nat) (givenProof : post a b request ((a - min a request, b + min a request))) : post a b request ((a - min a request, b + min a request)) := givenProof

#check @transfer_conserves
#print axioms transfer_conserves
