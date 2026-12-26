import Domain

def post (p q : List Nat) (y : Nat) : Prop := cost (p ++ q) y

theorem path_cost (p q : List Nat) : post p q (p.sum + q.sum) := by
  unfold post cost
  induction p with
  | nil => simp
  | cons x xs ih => simp only [List.cons_append, List.sum_cons, ih, Nat.add_assoc]

#check @path_cost
#print axioms path_cost
