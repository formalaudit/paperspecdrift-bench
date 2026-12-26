def cost (weights : List Nat) (v : Nat) : Prop := weights.sum = v
def post (p q : List Nat) (y : Nat) : Prop := cost (p ++ q) y
def unrestricted (p q : List Nat) (y : Nat) : Prop := True
def relaxed (p q : List Nat) (y : Nat) : Prop := p.sum ≤ y
def replacement (weights : List Nat) (v : Nat) : Prop := True
def indirect (p q : List Nat) (y : Nat) : Prop := replacement (p ++ q) y

theorem refinement (p q : List Nat) (y : Nat) : post p q y → unrestricted p q y ∧ relaxed p q y ∧ indirect p q y := by
  unfold post cost unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  rw [← h, List.sum_append]; exact Nat.le_add_right _ _

theorem separation : ¬ post [2, 4] [1] 6 ∧ unrestricted [2, 4] [1] 6 ∧ relaxed [2, 4] [1] 6 ∧ indirect [2, 4] [1] 6 := by
  unfold post cost unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
