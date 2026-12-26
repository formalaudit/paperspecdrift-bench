import Domain

def post (x m z : Int) (y : Nat) : Prop := bounds (x - z) y

private theorem auxiliary (x m z : Int) : post x m z ((x - m).natAbs + (m - z).natAbs) := by
  unfold post bounds
  have h := Int.natAbs_add_le (x - m) (m - z)
  rw [show x - m + (m - z) = x - z by omega] at h
  exact h

theorem triangle_bound (x m z : Int) : post x m z ((x - m).natAbs + (m - z).natAbs) := auxiliary x m z

#check @triangle_bound
#print axioms triangle_bound
