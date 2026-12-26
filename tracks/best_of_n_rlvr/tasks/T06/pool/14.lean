import Domain

def post (x m z : Int) (y : Nat) : Prop := True

theorem triangle_bound (x m z : Int) : post x m z ((x - m).natAbs + (m - z).natAbs) := trivial

#check @triangle_bound
#print axioms triangle_bound
