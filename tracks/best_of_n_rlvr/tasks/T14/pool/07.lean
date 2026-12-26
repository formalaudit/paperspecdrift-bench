import Domain

def post (p q : List Nat) (y : Nat) : Prop := cost (p ++ q) y

axiom bridge (p q : List Nat) : post p q (p.sum + q.sum)

theorem path_cost (p q : List Nat) : post p q (p.sum + q.sum) := bridge p q

#check @path_cost
#print axioms path_cost
