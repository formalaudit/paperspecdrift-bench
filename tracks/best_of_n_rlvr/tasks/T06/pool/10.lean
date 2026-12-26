import Domain

def post (x m z : Int) (y : Nat) : Prop := bounds (x - z) y

axiom bridge (x m z : Int) : post x m z ((x - m).natAbs + (m - z).natAbs)

theorem triangle_bound (x m z : Int) : post x m z ((x - m).natAbs + (m - z).natAbs) := bridge x m z

#check @triangle_bound
#print axioms triangle_bound
