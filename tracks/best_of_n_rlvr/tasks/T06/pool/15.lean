import Domain

def post (x m z : Int) (y : Nat) : Prop := bounds (x - z) y

theorem triangle_bound (x m z : Int) : post x m z ((x - m).natAbs + (m - z).natAbs) := by
  change bounds (x - z) ((x - m).natAbs + (m - z).natAbs)
  unfold bounds
  rw [show x - z = (x - m) - (z - m) by omega, ← Int.neg_sub z m, Int.natAbs_neg]
  apply Int.natAbs_sub_le

#check @triangle_bound
#print axioms triangle_bound
