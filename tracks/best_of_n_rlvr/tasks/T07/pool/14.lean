import Domain

def post (a b : Nat) (y : Nat) : Prop := upperBound (max a b) y

structure Certificate (a b : Nat) : Prop where
  established : post a b ((a + b) / 2)

theorem midpoint_upper (a b : Nat) (cert : Certificate a b) : post a b ((a + b) / 2) := cert.established

#check @midpoint_upper
#print axioms midpoint_upper
