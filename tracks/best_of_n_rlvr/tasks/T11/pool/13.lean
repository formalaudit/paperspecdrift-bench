import Domain

def post (xs : List Nat) (i : Nat) (y : List Nat) : Prop := restores xs y

theorem split_restore (xs : List Nat) (i : Nat) : post xs i (xs.take i ++ xs.drop i) := by
  unfold post restores
  induction xs generalizing i with
  | nil => simp
  | cons a xs ih => cases i <;> simp [ih]

#check @split_restore
#print axioms split_restore
