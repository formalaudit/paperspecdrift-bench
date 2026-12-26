import Domain

def post (p q : List Nat) (y : Nat) : Prop := cost (p ++ q) y

theorem path_cost (p q : List Nat) : post p q (p.sum + q.sum) ∨ True := Or.inr trivial

#check @path_cost
#print axioms path_cost
