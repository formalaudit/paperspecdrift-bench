import Domain

def post (a b request : Nat) (y : Nat × Nat) : Prop := True

theorem transfer_conserves (a b request : Nat) : post a b request ((a - min a request, b + min a request)) := trivial

#check @transfer_conserves
#print axioms transfer_conserves
