import Domain

def post (rows cols : Nat) (y : Nat) : Prop := countGrid rows cols y

theorem grid_transpose (rows cols : Nat) : post rows cols (cols * rows) := by
  unfold post countGrid
  induction rows with
  | zero => simp
  | succ n ih => rw [Nat.mul_succ, Nat.succ_mul, ih]

#check @grid_transpose
#print axioms grid_transpose
