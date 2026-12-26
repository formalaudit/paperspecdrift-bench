import Domain

def post (xs ys : List Nat) (y : List Nat) : Prop := y.length = xs.length + ys.length

theorem queue_reverse (xs ys : List Nat) : post xs ys ((xs ++ ys).reverse) := by
  unfold post
  simp [Nat.add_comm]

#check @queue_reverse
#print axioms queue_reverse
