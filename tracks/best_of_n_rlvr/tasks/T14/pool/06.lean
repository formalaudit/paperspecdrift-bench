import Domain

def post (p q : List Nat) (y : Nat) : Prop := cost (p ++ q) y

private theorem auxiliary (p q : List Nat) : post p q (p.sum + q.sum) := by
  unfold post cost
  simp

theorem path_cost (p q : List Nat) : post p q (p.sum + q.sum) := auxiliary p q

#check @path_cost
#print axioms path_cost
