import Domain

def post (x z : Int) (y : Nat) : Prop := distance (x - z) y

theorem metric_symmetry (x z : Int) : post x z ((z - x).natAbs) := by
  unfold post distance
  exact (Int.natAbs_neg (x - z)).symm.trans (congrArg Int.natAbs (Int.neg_sub _ _))

#check @metric_symmetry
#print axioms metric_symmetry
