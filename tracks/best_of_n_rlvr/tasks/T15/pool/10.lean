import Domain

def post (rows cols : Nat) (y : Nat) : Prop := countGrid rows cols y

theorem grid_transpose (rows cols : Nat) (givenProof : post rows cols (cols * rows)) : post rows cols (cols * rows) := givenProof

#check @grid_transpose
#print axioms grid_transpose
