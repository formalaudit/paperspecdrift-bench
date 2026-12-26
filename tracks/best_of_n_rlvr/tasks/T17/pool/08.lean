import Domain

def post (pending batch : Nat) (y : Nat) : Prop := y ≤ pending + batch

theorem acknowledge (pending batch : Nat) : post pending batch (pending + batch - batch) := by
  unfold post
  exact Nat.sub_le _ _

#check @acknowledge
#print axioms acknowledge
