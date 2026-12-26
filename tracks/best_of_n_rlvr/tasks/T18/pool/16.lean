import Domain

def post (cap size : Nat) (y : Nat) : Prop := withinCapacity cap y

theorem bounded_enqueue (cap size : Nat) : post cap size (min (size + 1) cap) := by
  unfold post withinCapacity
  rw [Nat.min_def]; split <;> omega

#check @bounded_enqueue
#print axioms bounded_enqueue
