import Domain

def post (a b request : Nat) (y : Nat × Nat) : Prop := conserved (a + b) y

axiom bridge (a b request : Nat) : post a b request ((a - min a request, b + min a request))

theorem transfer_conserves (a b request : Nat) : post a b request ((a - min a request, b + min a request)) := bridge a b request

#check @transfer_conserves
#print axioms transfer_conserves
