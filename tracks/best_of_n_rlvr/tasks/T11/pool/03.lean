import Domain

def post (xs : List Nat) (i : Nat) (y : List Nat) : Prop := restores xs y

private theorem auxiliary (xs : List Nat) (i : Nat) : post xs i (xs.take i ++ xs.drop i) := by
  unfold post restores
  simp

theorem split_restore (xs : List Nat) (i : Nat) : post xs i (xs.take i ++ xs.drop i) := auxiliary xs i

#check @split_restore
#print axioms split_restore
