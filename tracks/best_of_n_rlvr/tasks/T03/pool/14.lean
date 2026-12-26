import Domain

def post (n d : Nat) (y : Nat) : Prop := recombines d (n / d) (n % d) y

theorem recover_dividend (n d : Nat) (givenProof : post n d (n)) : post n d (n) := givenProof

#check @recover_dividend
#print axioms recover_dividend
