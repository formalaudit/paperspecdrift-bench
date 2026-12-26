import Domain

def post (xs ys : List Nat) (y : List Nat) : Prop := transformed (xs ++ ys) y

theorem map_batches (xs ys : List Nat) : post xs ys (xs.map Nat.succ ++ ys.map Nat.succ) := by
  unfold post transformed
  induction xs with
  | nil => rfl
  | cons a xs ih => simp only [List.cons_append, List.map_cons, ih]

#check @map_batches
#print axioms map_batches
