import Domain

def post (rows cols : Nat) (y : Nat) : Prop := rows ∣ y

theorem grid_transpose (rows cols : Nat) : post rows cols (cols * rows) := by
  unfold post
  exact Nat.dvd_mul_left _ _

#check @grid_transpose
#print axioms grid_transpose
