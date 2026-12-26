import Domain

def post (a b request : Nat) (y : Nat × Nat) : Prop := conserved (a + b) y

theorem transfer_conserves (a b request : Nat) : post a b request ((a - min a request, b + min a request)) := by
  unfold post conserved
  dsimp
  rw [Nat.add_comm b, ← Nat.add_assoc, Nat.sub_add_cancel (Nat.min_le_left a request)]

#check @transfer_conserves
#print axioms transfer_conserves
