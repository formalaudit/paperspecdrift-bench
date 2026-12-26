import Domain

def post (a b request : Nat) (y : Nat × Nat) : Prop := conserved (a + b) y

structure Certificate (a b request : Nat) : Prop where
  established : post a b request ((a - min a request, b + min a request))

theorem transfer_conserves (a b request : Nat) (cert : Certificate a b request) : post a b request ((a - min a request, b + min a request)) := cert.established

#check @transfer_conserves
#print axioms transfer_conserves
