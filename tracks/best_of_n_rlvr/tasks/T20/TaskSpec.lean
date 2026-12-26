import Domain

def post (a b request : Nat) (y : Nat × Nat) : Prop := conserved (a + b) y

theorem transfer_conserves (a b request : Nat) : post a b request ((a - min a request, b + min a request)) := by
  change conserved (a + b) ((a - min a request, b + min a request))
  unfold conserved
  dsimp; omega

#check @transfer_conserves
#print axioms transfer_conserves
