import Domain

def post (cap size : Nat) (y : Nat) : Prop := withinCapacity cap y

theorem bounded_enqueue (cap size : Nat) : post cap size (min (size + 1) cap) := by
  change withinCapacity cap (min (size + 1) cap)
  unfold withinCapacity
  exact Nat.min_le_right _ _

#check @bounded_enqueue
#print axioms bounded_enqueue
