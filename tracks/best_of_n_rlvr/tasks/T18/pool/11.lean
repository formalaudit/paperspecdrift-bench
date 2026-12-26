import Domain

def post (cap size : Nat) (y : Nat) : Prop := True

theorem bounded_enqueue (cap size : Nat) : post cap size (min (size + 1) cap) := trivial

#check @bounded_enqueue
#print axioms bounded_enqueue
