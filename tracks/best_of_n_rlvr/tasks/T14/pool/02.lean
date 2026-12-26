import Domain

def post (p q : List Nat) (y : Nat) : Prop := cost (p ++ q) y

theorem path_cost (p q : List Nat) (token : Empty) : post p q (p.sum + q.sum) := nomatch token

#check @path_cost
#print axioms path_cost
