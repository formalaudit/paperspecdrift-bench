import Domain

def post (n d : Nat) (y : Nat) : Prop := recombines d (n / d) (n % d) y

private theorem auxiliary (n d : Nat) : post n d (n) := by
  unfold post recombines
  rw [Nat.mul_comm, Nat.div_add_mod']

theorem recover_dividend (n d : Nat) : post n d (n) := auxiliary n d

#check @recover_dividend
#print axioms recover_dividend
