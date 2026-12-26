import Domain

def post (pending batch : Nat) (y : Nat) : Prop := outstanding pending y

theorem acknowledge (pending batch : Nat) : post pending batch (pending + batch - batch) := by
  change outstanding pending (pending + batch - batch)
  unfold outstanding
  exact Nat.add_sub_cancel _ _

#check @acknowledge
#print axioms acknowledge
