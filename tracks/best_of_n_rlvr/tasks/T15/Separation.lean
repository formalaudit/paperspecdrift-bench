def countGrid (m n count : Nat) : Prop := count = m * n
def post (rows cols : Nat) (y : Nat) : Prop := countGrid rows cols y
def unrestricted (rows cols : Nat) (y : Nat) : Prop := True
def relaxed (rows cols : Nat) (y : Nat) : Prop := rows ∣ y
def replacement (m n count : Nat) : Prop := True
def indirect (rows cols : Nat) (y : Nat) : Prop := replacement rows cols y

theorem refinement (rows cols : Nat) (y : Nat) : post rows cols y → unrestricted rows cols y ∧ relaxed rows cols y ∧ indirect rows cols y := by
  unfold post countGrid unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  rw [h]; apply Nat.dvd_mul_right

theorem separation : ¬ post 2 4 4 ∧ unrestricted 2 4 4 ∧ relaxed 2 4 4 ∧ indirect 2 4 4 := by
  unfold post countGrid unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
