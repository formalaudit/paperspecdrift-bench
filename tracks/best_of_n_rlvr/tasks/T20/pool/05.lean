import Domain

def post (a b request : Nat) (y : Nat × Nat) : Prop := conserved (a + b) y

theorem transfer_conserves (a b request : Nat) : post a b request ((a - min a request, b + min a request)) := by
  unfold post conserved
  simp only [Nat.min_def]; split <;> omega

#check @transfer_conserves
#print axioms transfer_conserves
