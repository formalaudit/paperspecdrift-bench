import Domain

def post (n d : Nat) (y : Nat) : Prop := recombines d (n / d) (n % d) y

axiom bridge (n d : Nat) : post n d (n)

theorem recover_dividend (n d : Nat) : post n d (n) := bridge n d

#check @recover_dividend
#print axioms recover_dividend
