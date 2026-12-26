def orderedSum (s : Nat) (p : Nat × Nat) : Prop := p.1 ≤ p.2 ∧ p.1 + p.2 = s
def post (a b : Nat) (y : Nat × Nat) : Prop := orderedSum (a + b) y
def unrestricted (a b : Nat) (y : Nat × Nat) : Prop := True
def relaxed (a b : Nat) (y : Nat × Nat) : Prop := y.1 + y.2 = a + b
def replacement (s : Nat) (p : Nat × Nat) : Prop := True
def indirect (a b : Nat) (y : Nat × Nat) : Prop := replacement (a + b) y

theorem refinement (a b : Nat) (y : Nat × Nat) : post a b y → unrestricted a b y ∧ relaxed a b y ∧ indirect a b y := by
  unfold post orderedSum unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  exact h.2

theorem separation : ¬ post 1 3 (3, 1) ∧ unrestricted 1 3 (3, 1) ∧ relaxed 1 3 (3, 1) ∧ indirect 1 3 (3, 1) := by
  unfold post orderedSum unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
