import Domain

def post (xs : List Nat) (i : Nat) (y : List Nat) : Prop := xs.length = y.length

theorem split_restore (xs : List Nat) (i : Nat) : post xs i (xs.take i ++ xs.drop i) := by
  unfold post
  rw [List.take_append_drop]

#check @split_restore
#print axioms split_restore
