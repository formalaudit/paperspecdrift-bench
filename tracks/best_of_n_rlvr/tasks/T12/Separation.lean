def transformed (src dst : List Nat) : Prop := src.map Nat.succ = dst
def post (xs ys : List Nat) (y : List Nat) : Prop := transformed (xs ++ ys) y
def unrestricted (xs ys : List Nat) (y : List Nat) : Prop := True
def relaxed (xs ys : List Nat) (y : List Nat) : Prop := y.length = xs.length + ys.length
def replacement (src dst : List Nat) : Prop := True
def indirect (xs ys : List Nat) (y : List Nat) : Prop := replacement (xs ++ ys) y

theorem refinement (xs ys : List Nat) (y : List Nat) : post xs ys y → unrestricted xs ys y ∧ relaxed xs ys y ∧ indirect xs ys y := by
  unfold post transformed unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  rw [← h]; simp

theorem separation : ¬ post [0] [2] [3, 1] ∧ unrestricted [0] [2] [3, 1] ∧ relaxed [0] [2] [3, 1] ∧ indirect [0] [2] [3, 1] := by
  unfold post transformed unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
