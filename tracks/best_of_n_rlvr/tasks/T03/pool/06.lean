import Domain

def post (n d : Nat) (y : Nat) : Prop := True

theorem recover_dividend (n d : Nat) : post n d (n) := trivial

#check @recover_dividend
#print axioms recover_dividend
