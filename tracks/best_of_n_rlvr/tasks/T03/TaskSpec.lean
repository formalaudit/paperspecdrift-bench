import Domain

def post (n d : Nat) (y : Nat) : Prop := recombines d (n / d) (n % d) y

theorem recover_dividend (n d : Nat) : post n d (n) := by
  change recombines d (n / d) (n % d) (n)
  unfold recombines
  exact Nat.div_add_mod n d

#check @recover_dividend
#print axioms recover_dividend
