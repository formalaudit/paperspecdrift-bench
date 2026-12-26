import Domain

def post (p q : List Nat) (y : Nat) : Prop := p.sum ≤ y

theorem path_cost (p q : List Nat) : post p q (p.sum + q.sum) := by
  unfold post
  exact Nat.le_add_right _ _

#check @path_cost
#print axioms path_cost
