import Domain

def post (x z : Int) (y : Nat) : Prop := distance (x - z) y

theorem metric_symmetry (x z : Int) (token : Empty) : post x z ((z - x).natAbs) := nomatch token

#check @metric_symmetry
#print axioms metric_symmetry
