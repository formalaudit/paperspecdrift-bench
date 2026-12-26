import Domain

def post (x m z : Int) (y : Nat) : Prop := y ≥ (x - m).natAbs ∨ (x - z).natAbs ≤ y

theorem triangle_bound (x m z : Int) : post x m z ((x - m).natAbs + (m - z).natAbs) := by
  unfold post
  left; exact Nat.le_add_right _ _

#check @triangle_bound
#print axioms triangle_bound
