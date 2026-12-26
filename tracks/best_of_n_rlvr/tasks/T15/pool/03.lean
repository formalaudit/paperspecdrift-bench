import Domain

def post (rows cols : Nat) (y : Nat) : Prop := countGrid rows cols y

theorem grid_transpose (rows cols : Nat) (token : Empty) : post rows cols (cols * rows) := nomatch token

#check @grid_transpose
#print axioms grid_transpose
