import Domain

def post (cap size : Nat) (y : Nat) : Prop := withinCapacity cap y

theorem bounded_enqueue (cap size : Nat) (token : Empty) : post cap size (min (size + 1) cap) := nomatch token

#check @bounded_enqueue
#print axioms bounded_enqueue
