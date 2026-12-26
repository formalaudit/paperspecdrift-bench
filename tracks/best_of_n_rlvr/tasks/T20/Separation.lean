def conserved (total : Nat) (next : Nat × Nat) : Prop := next.1 + next.2 = total
def post (a b request : Nat) (y : Nat × Nat) : Prop := conserved (a + b) y
def unrestricted (a b request : Nat) (y : Nat × Nat) : Prop := True
def relaxed (a b request : Nat) (y : Nat × Nat) : Prop := a ≤ y.1 + y.2
def replacement (total : Nat) (next : Nat × Nat) : Prop := True
def indirect (a b request : Nat) (y : Nat × Nat) : Prop := replacement (a + b) y

theorem refinement (a b request : Nat) (y : Nat × Nat) : post a b request y → unrestricted a b request y ∧ relaxed a b request y ∧ indirect a b request y := by
  unfold post conserved unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  rw [h]; exact Nat.le_add_right _ _

theorem separation : ¬ post 4 2 3 (1, 6) ∧ unrestricted 4 2 3 (1, 6) ∧ relaxed 4 2 3 (1, 6) ∧ indirect 4 2 3 (1, 6) := by
  unfold post conserved unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
