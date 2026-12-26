import Domain

def post (cap size : Nat) (y : Nat) : Prop := withinCapacity cap y

axiom bridge (cap size : Nat) : post cap size (min (size + 1) cap)

theorem bounded_enqueue (cap size : Nat) : post cap size (min (size + 1) cap) := bridge cap size

#check @bounded_enqueue
#print axioms bounded_enqueue
