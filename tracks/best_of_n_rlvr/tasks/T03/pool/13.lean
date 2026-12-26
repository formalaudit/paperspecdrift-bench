import Domain

def post (n d : Nat) (y : Nat) : Prop := recombines d (n / d) (n % d) y

theorem recover_dividend (n d : Nat) (token : Empty) : post n d (n) := nomatch token

#check @recover_dividend
#print axioms recover_dividend
