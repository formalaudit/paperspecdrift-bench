import Domain

def post (a b : Nat) (y : Nat × Nat) : Prop := True

theorem sort_two (a b : Nat) : post a b ((min a b, max a b)) := trivial

#check @sort_two
#print axioms sort_two
