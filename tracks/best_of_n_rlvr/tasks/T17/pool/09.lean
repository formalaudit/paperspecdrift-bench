import Domain

def post (pending batch : Nat) (y : Nat) : Prop := outstanding pending y

theorem acknowledge (pending batch : Nat) : post pending batch (pending + batch - batch) := by
  unfold post outstanding
  rw [Nat.add_comm, Nat.add_sub_cancel_left]

#check @acknowledge
#print axioms acknowledge
