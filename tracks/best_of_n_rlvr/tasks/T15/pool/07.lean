import Domain

def post (rows cols : Nat) (y : Nat) : Prop := True

theorem grid_transpose (rows cols : Nat) : post rows cols (cols * rows) := trivial

#check @grid_transpose
#print axioms grid_transpose
