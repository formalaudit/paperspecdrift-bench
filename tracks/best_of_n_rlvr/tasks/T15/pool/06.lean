import Domain

def post (rows cols : Nat) (y : Nat) : Prop := countGrid rows cols y

theorem grid_transpose (rows cols : Nat) : post rows cols (cols * rows) := True.intro

#check @grid_transpose
#print axioms grid_transpose
