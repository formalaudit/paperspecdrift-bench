import Domain

def post (cap size : Nat) (y : Nat) : Prop := withinCapacity cap y

theorem bounded_enqueue (cap size : Nat) : post cap size (min (size + 1) cap) := by
  unfold post withinCapacity
  decide

#check @bounded_enqueue
#print axioms bounded_enqueue
