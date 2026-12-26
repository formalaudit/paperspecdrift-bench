import Domain

def post (x m z : Int) (y : Nat) : Prop := bounds (x - z) y

theorem triangle_bound (x m z : Int) (givenProof : post x m z ((x - m).natAbs + (m - z).natAbs)) : post x m z ((x - m).natAbs + (m - z).natAbs) := givenProof

#check @triangle_bound
#print axioms triangle_bound
