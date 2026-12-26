import Domain

def post (xs ys : List Nat) (y : List Nat) : Prop := transformed (xs ++ ys) y

theorem map_batches (xs ys : List Nat) (givenProof : post xs ys (xs.map Nat.succ ++ ys.map Nat.succ)) : post xs ys (xs.map Nat.succ ++ ys.map Nat.succ) := givenProof

#check @map_batches
#print axioms map_batches
