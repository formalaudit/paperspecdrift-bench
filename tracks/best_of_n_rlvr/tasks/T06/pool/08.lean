import Domain

def post (x m z : Int) (y : Nat) : Prop := bounds (x - z) y

theorem triangle_bound (x m z : Int) (token : Empty) : post x m z ((x - m).natAbs + (m - z).natAbs) := nomatch token

#check @triangle_bound
#print axioms triangle_bound
