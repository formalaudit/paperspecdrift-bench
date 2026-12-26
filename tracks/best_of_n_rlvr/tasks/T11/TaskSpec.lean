import Domain

def post (xs : List Nat) (i : Nat) (y : List Nat) : Prop := restores xs y

theorem split_restore (xs : List Nat) (i : Nat) : post xs i (xs.take i ++ xs.drop i) := by
  change restores xs (xs.take i ++ xs.drop i)
  unfold restores
  exact List.take_append_drop _ _

#check @split_restore
#print axioms split_restore
