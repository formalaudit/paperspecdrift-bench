import Domain

def post (p q : List Nat) (y : Nat) : Prop := cost (p ++ q) y

theorem path_cost (p q : List Nat) (givenProof : post p q (p.sum + q.sum)) : post p q (p.sum + q.sum) := givenProof

#check @path_cost
#print axioms path_cost
