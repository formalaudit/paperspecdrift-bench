def expansion (u v w : Nat) : Prop := w = u + v
def post (a b c : Nat) (y : Nat) : Prop := expansion (a * b) (a * c) y
def unrestricted (a b c : Nat) (y : Nat) : Prop := True
def relaxed (a b c : Nat) (y : Nat) : Prop := a * b ≤ y
def replacement (u v w : Nat) : Prop := True
def indirect (a b c : Nat) (y : Nat) : Prop := replacement (a * b) (a * c) y

theorem refinement (a b c : Nat) (y : Nat) : post a b c y → unrestricted a b c y ∧ relaxed a b c y ∧ indirect a b c y := by
  unfold post expansion unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  rw [h]; exact Nat.le_add_right _ _

theorem separation : ¬ post 2 3 4 6 ∧ unrestricted 2 3 4 6 ∧ relaxed 2 3 4 6 ∧ indirect 2 3 4 6 := by
  unfold post expansion unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
