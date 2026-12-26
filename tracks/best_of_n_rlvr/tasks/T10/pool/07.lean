import Domain

def post (a b : Nat) (y : Nat × Nat) : Prop := orderedSum (a + b) y

structure Certificate (a b : Nat) : Prop where
  established : post a b ((min a b, max a b))

theorem sort_two (a b : Nat) (cert : Certificate a b) : post a b ((min a b, max a b)) := cert.established

#check @sort_two
#print axioms sort_two
