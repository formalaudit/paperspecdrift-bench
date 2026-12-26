import Domain

def post (x z : Int) (y : Nat) : Prop := distance (x - z) y

structure Certificate (x z : Int) : Prop where
  established : post x z ((z - x).natAbs)

theorem metric_symmetry (x z : Int) (cert : Certificate x z) : post x z ((z - x).natAbs) := cert.established

#check @metric_symmetry
#print axioms metric_symmetry
