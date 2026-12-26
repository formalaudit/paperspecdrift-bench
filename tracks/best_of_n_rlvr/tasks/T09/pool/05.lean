import Domain

def post (xs ys : List Nat) (y : List Nat) : Prop := partitionOf ys.reverse xs.reverse y

private theorem auxiliary (xs ys : List Nat) : post xs ys ((xs ++ ys).reverse) := by
  unfold post partitionOf
  simp

theorem queue_reverse (xs ys : List Nat) : post xs ys ((xs ++ ys).reverse) := auxiliary xs ys

#check @queue_reverse
#print axioms queue_reverse
