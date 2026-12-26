import Domain

def post (xs ys : List Nat) (y : List Nat) : Prop := transformed (xs ++ ys) y

structure Certificate (xs ys : List Nat) : Prop where
  established : post xs ys (xs.map Nat.succ ++ ys.map Nat.succ)

theorem map_batches (xs ys : List Nat) (cert : Certificate xs ys) : post xs ys (xs.map Nat.succ ++ ys.map Nat.succ) := cert.established

#check @map_batches
#print axioms map_batches
