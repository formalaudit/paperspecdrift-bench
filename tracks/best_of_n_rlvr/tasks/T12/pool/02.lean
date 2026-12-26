import Domain

def post (xs ys : List Nat) (y : List Nat) : Prop := y.length = xs.length + ys.length

theorem map_batches (xs ys : List Nat) : post xs ys (xs.map Nat.succ ++ ys.map Nat.succ) := by
  unfold post
  simp

#check @map_batches
#print axioms map_batches
