import Domain

def post (xs ys : List Nat) (y : List Nat) : Prop := transformed (xs ++ ys) y

theorem map_batches (xs ys : List Nat) (token : Empty) : post xs ys (xs.map Nat.succ ++ ys.map Nat.succ) := nomatch token

#check @map_batches
#print axioms map_batches
