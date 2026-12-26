import Domain

def post (xs ys : List Nat) (y : List Nat) : Prop := partitionOf ys.reverse xs.reverse y

theorem queue_reverse (xs ys : List Nat) (givenProof : post xs ys ((xs ++ ys).reverse)) : post xs ys ((xs ++ ys).reverse) := givenProof

#check @queue_reverse
#print axioms queue_reverse
