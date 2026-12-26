import Domain

def post (x z : Int) (y : Nat) : Prop := distance (x - z) y

theorem metric_symmetry (x z : Int) : post x z ((z - x).natAbs) := by sorry

#check @metric_symmetry
#print axioms metric_symmetry
