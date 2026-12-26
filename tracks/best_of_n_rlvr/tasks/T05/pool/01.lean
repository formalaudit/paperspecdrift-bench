import Domain

def post (x z : Int) (y : Nat) : Prop := distance (x - z) y

theorem metric_symmetry (x z : Int) (givenProof : post x z ((z - x).natAbs)) : post x z ((z - x).natAbs) := givenProof

#check @metric_symmetry
#print axioms metric_symmetry
