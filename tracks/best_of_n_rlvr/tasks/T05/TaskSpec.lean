import Domain

def post (x z : Int) (y : Nat) : Prop := distance (x - z) y

theorem metric_symmetry (x z : Int) : post x z ((z - x).natAbs) := by
  change distance (x - z) ((z - x).natAbs)
  unfold distance
  rw [← Int.neg_sub, Int.natAbs_neg]

#check @metric_symmetry
#print axioms metric_symmetry
