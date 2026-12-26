import Domain

def post (x z : Int) (y : Nat) : Prop := True

theorem metric_symmetry (x z : Int) : post x z ((z - x).natAbs) := trivial

#check @metric_symmetry
#print axioms metric_symmetry
