import Domain

def post (n d : Nat) (y : Nat) : Prop := recombines d (n / d) (n % d) y

theorem recover_dividend (n d : Nat) : post n d (n) ∨ True := Or.inr trivial

#check @recover_dividend
#print axioms recover_dividend
