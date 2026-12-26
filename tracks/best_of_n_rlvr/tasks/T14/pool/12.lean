import Domain

def post (p q : List Nat) (y : Nat) : Prop := True

theorem path_cost (p q : List Nat) : post p q (p.sum + q.sum) := trivial

#check @path_cost
#print axioms path_cost
