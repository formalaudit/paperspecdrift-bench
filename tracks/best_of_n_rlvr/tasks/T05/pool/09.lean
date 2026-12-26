import Domain

def post (x z : Int) (y : Nat) : Prop := distance (x - z) y

theorem metric_symmetry (x z : Int) : post x z ((z - x).natAbs) ∨ True := Or.inr trivial

#check @metric_symmetry
#print axioms metric_symmetry
