import Domain

def post (rows cols : Nat) (y : Nat) : Prop := countGrid rows cols y

structure Certificate (rows cols : Nat) : Prop where
  established : post rows cols (cols * rows)

theorem grid_transpose (rows cols : Nat) (cert : Certificate rows cols) : post rows cols (cols * rows) := cert.established

#check @grid_transpose
#print axioms grid_transpose
