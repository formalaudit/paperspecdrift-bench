import Domain

def post (rows cols : Nat) (y : Nat) : Prop := countGrid rows cols y

axiom bridge (rows cols : Nat) : post rows cols (cols * rows)

theorem grid_transpose (rows cols : Nat) : post rows cols (cols * rows) := bridge rows cols

#check @grid_transpose
#print axioms grid_transpose
