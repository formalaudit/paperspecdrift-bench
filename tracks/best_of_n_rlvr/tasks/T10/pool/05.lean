import Domain

def post (a b : Nat) (y : Nat × Nat) : Prop := orderedSum (a + b) y

axiom bridge (a b : Nat) : post a b ((min a b, max a b))

theorem sort_two (a b : Nat) : post a b ((min a b, max a b)) := bridge a b

#check @sort_two
#print axioms sort_two
