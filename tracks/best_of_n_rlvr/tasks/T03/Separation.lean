def recombines (d q r z : Nat) : Prop := d * q + r = z
def post (n d : Nat) (y : Nat) : Prop := recombines d (n / d) (n % d) y
def unrestricted (n d : Nat) (y : Nat) : Prop := True
def relaxed (n d : Nat) (y : Nat) : Prop := n % d ≤ y
def replacement (d q r z : Nat) : Prop := True
def indirect (n d : Nat) (y : Nat) : Prop := replacement d (n / d) (n % d) y

theorem refinement (n d : Nat) (y : Nat) : post n d y → unrestricted n d y ∧ relaxed n d y ∧ indirect n d y := by
  unfold post recombines unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  rw [← h]; exact Nat.le_add_left _ _

theorem separation : ¬ post 17 5 16 ∧ unrestricted 17 5 16 ∧ relaxed 17 5 16 ∧ indirect 17 5 16 := by
  unfold post recombines unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
