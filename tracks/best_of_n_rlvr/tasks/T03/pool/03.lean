import Domain

def post (n d : Nat) (y : Nat) : Prop := recombines d (n / d) (n % d) y

theorem recover_dividend (n d : Nat) : post n d (n) := by
  unfold post recombines
  cases d with
  | zero => simp
  | succ d => exact Nat.div_add_mod n _

#check @recover_dividend
#print axioms recover_dividend
