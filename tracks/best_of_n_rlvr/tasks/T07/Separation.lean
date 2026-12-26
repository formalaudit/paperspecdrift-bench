def upperBound (cap u : Nat) : Prop := u ≤ cap
def post (a b : Nat) (y : Nat) : Prop := upperBound (max a b) y
def unrestricted (a b : Nat) (y : Nat) : Prop := True
def relaxed (a b : Nat) (y : Nat) : Prop := y ≤ a + b
def replacement (cap u : Nat) : Prop := True
def indirect (a b : Nat) (y : Nat) : Prop := replacement (max a b) y

theorem refinement (a b : Nat) (y : Nat) : post a b y → unrestricted a b y ∧ relaxed a b y ∧ indirect a b y := by
  unfold post upperBound unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  omega

theorem separation : ¬ post 2 4 5 ∧ unrestricted 2 4 5 ∧ relaxed 2 4 5 ∧ indirect 2 4 5 := by
  unfold post upperBound unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
