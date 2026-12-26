import Domain

def post (p q : List Nat) (y : Nat) : Prop := cost (p ++ q) y

theorem path_cost (p q : List Nat) : post p q (p.sum + q.sum) := by
  change cost (p ++ q) (p.sum + q.sum)
  unfold cost
  exact List.sum_append

#check @path_cost
#print axioms path_cost
