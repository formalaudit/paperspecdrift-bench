import Domain

def post (x m z : Int) (y : Nat) : Prop := bounds (x - z) y

theorem triangle_bound (x m z : Int) : post x m z ((x - m).natAbs + (m - z).natAbs) := by
  change bounds (x - z) ((x - m).natAbs + (m - z).natAbs)
  unfold bounds
  rw [show x - z = (x - m) + (m - z) by omega]
  apply Int.natAbs_add_le

#check @triangle_bound
#print axioms triangle_bound
