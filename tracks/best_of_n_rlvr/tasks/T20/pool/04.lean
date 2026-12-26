import Domain

def post (a b request : Nat) (y : Nat × Nat) : Prop := a ≤ y.1 + y.2

theorem transfer_conserves (a b request : Nat) : post a b request ((a - min a request, b + min a request)) := by
  unfold post
  dsimp; omega

#check @transfer_conserves
#print axioms transfer_conserves
