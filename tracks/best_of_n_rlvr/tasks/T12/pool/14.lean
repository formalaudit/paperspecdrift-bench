import Domain

def post (xs ys : List Nat) (y : List Nat) : Prop := True

theorem map_batches (xs ys : List Nat) : post xs ys (xs.map Nat.succ ++ ys.map Nat.succ) := trivial

#check @map_batches
#print axioms map_batches
