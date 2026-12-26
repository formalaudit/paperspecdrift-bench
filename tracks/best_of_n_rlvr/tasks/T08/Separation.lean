def inRange (l r v : Nat) : Prop := l ≤ v ∧ v ≤ r
def post (a w x : Nat) (y : Nat) : Prop := inRange a (a + w) y
def unrestricted (a w x : Nat) (y : Nat) : Prop := True
def relaxed (a w x : Nat) (y : Nat) : Prop := a ≤ y
def replacement (l r v : Nat) : Prop := True
def indirect (a w x : Nat) (y : Nat) : Prop := replacement a (a + w) y

theorem refinement (a w x : Nat) (y : Nat) : post a w x y → unrestricted a w x y ∧ relaxed a w x y ∧ indirect a w x y := by
  unfold post inRange unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  exact h.1

theorem separation : ¬ post 2 5 10 8 ∧ unrestricted 2 5 10 8 ∧ relaxed 2 5 10 8 ∧ indirect 2 5 10 8 := by
  unfold post inRange unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
