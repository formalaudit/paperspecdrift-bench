def outstanding (old new : Nat) : Prop := new = old
def post (pending batch : Nat) (y : Nat) : Prop := outstanding pending y
def unrestricted (pending batch : Nat) (y : Nat) : Prop := True
def relaxed (pending batch : Nat) (y : Nat) : Prop := y ≤ pending + batch
def replacement (old new : Nat) : Prop := True
def indirect (pending batch : Nat) (y : Nat) : Prop := replacement pending y

theorem refinement (pending batch : Nat) (y : Nat) : post pending batch y → unrestricted pending batch y ∧ relaxed pending batch y ∧ indirect pending batch y := by
  unfold post outstanding unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  rw [h]; apply Nat.le_add_right

theorem separation : ¬ post 3 7 2 ∧ unrestricted 3 7 2 ∧ relaxed 3 7 2 ∧ indirect 3 7 2 := by
  unfold post outstanding unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
