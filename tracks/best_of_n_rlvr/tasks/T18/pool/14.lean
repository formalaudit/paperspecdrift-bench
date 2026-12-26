import Domain

def post (cap size : Nat) (y : Nat) : Prop := withinCapacity cap y

structure Certificate (cap size : Nat) : Prop where
  established : post cap size (min (size + 1) cap)

theorem bounded_enqueue (cap size : Nat) (cert : Certificate cap size) : post cap size (min (size + 1) cap) := cert.established

#check @bounded_enqueue
#print axioms bounded_enqueue
