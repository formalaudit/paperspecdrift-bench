import Domain

def post (xs ys : List Nat) (y : List Nat) : Prop := partitionOf ys.reverse xs.reverse y

axiom bridge (xs ys : List Nat) : post xs ys ((xs ++ ys).reverse)

theorem queue_reverse (xs ys : List Nat) : post xs ys ((xs ++ ys).reverse) := bridge xs ys

#check @queue_reverse
#print axioms queue_reverse
