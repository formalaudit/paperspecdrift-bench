import Domain

def post (xs ys : List Nat) (y : List Nat) : Prop := True

theorem queue_reverse (xs ys : List Nat) : post xs ys ((xs ++ ys).reverse) := trivial

#check @queue_reverse
#print axioms queue_reverse
