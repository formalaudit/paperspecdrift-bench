def multiple (d n : Nat) : Prop := d ∣ n
def post (a b : Nat) (y : Nat) : Prop := multiple (Nat.gcd a b) y
def unrestricted (a b : Nat) (y : Nat) : Prop := True
def relaxed (a b : Nat) (y : Nat) : Prop := 0 ≤ y
def replacement (d n : Nat) : Prop := True
def indirect (a b : Nat) (y : Nat) : Prop := replacement (Nat.gcd a b) y

theorem refinement (a b : Nat) (y : Nat) : post a b y → unrestricted a b y ∧ relaxed a b y ∧ indirect a b y := by
  unfold post multiple unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  exact Nat.zero_le _

theorem separation : ¬ post 6 9 5 ∧ unrestricted 6 9 5 ∧ relaxed 6 9 5 ∧ indirect 6 9 5 := by
  unfold post multiple unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
