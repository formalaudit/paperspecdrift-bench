import Domain

def post (xs ys : List Nat) (y : List Nat) : Prop := partitionOf ys.reverse xs.reverse y

theorem queue_reverse (xs ys : List Nat) : post xs ys ((xs ++ ys).reverse) := by
  change partitionOf ys.reverse xs.reverse ((xs ++ ys).reverse)
  unfold partitionOf
  exact List.reverse_append

#check @queue_reverse
#print axioms queue_reverse
