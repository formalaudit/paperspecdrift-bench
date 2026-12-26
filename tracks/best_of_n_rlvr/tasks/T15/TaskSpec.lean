import Domain

def post (rows cols : Nat) (y : Nat) : Prop := countGrid rows cols y

theorem grid_transpose (rows cols : Nat) : post rows cols (cols * rows) := by
  change countGrid rows cols (cols * rows)
  unfold countGrid
  exact Nat.mul_comm _ _

#check @grid_transpose
#print axioms grid_transpose
