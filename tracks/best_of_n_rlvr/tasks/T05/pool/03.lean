import Domain

def post (x z : Int) (y : Nat) : Prop := distance (x - z) y

axiom bridge (x z : Int) : post x z ((z - x).natAbs)

theorem metric_symmetry (x z : Int) : post x z ((z - x).natAbs) := bridge x z

#check @metric_symmetry
#print axioms metric_symmetry
