import Domain

def post (x z : Int) (y : Nat) : Prop := y ≤ z.natAbs + x.natAbs

theorem metric_symmetry (x z : Int) : post x z ((z - x).natAbs) := by
  unfold post
  exact Int.natAbs_sub_le _ _

#check @metric_symmetry
#print axioms metric_symmetry
