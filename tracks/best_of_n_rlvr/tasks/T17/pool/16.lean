import Domain

def post (pending batch : Nat) (y : Nat) : Prop := outstanding pending y

private theorem auxiliary (pending batch : Nat) : post pending batch (pending + batch - batch) := by
  unfold post outstanding
  omega

theorem acknowledge (pending batch : Nat) : post pending batch (pending + batch - batch) := auxiliary pending batch

#check @acknowledge
#print axioms acknowledge
