def partitionOf (l r v : List Nat) : Prop := v = l ++ r
def post (xs ys : List Nat) (y : List Nat) : Prop := partitionOf ys.reverse xs.reverse y
def unrestricted (xs ys : List Nat) (y : List Nat) : Prop := True
def relaxed (xs ys : List Nat) (y : List Nat) : Prop := y.length = xs.length + ys.length
def replacement (l r v : List Nat) : Prop := True
def indirect (xs ys : List Nat) (y : List Nat) : Prop := replacement ys.reverse xs.reverse y

theorem refinement (xs ys : List Nat) (y : List Nat) : post xs ys y → unrestricted xs ys y ∧ relaxed xs ys y ∧ indirect xs ys y := by
  unfold post partitionOf unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  rw [h]; simp [Nat.add_comm]

theorem separation : ¬ post [1] [2] [1, 2] ∧ unrestricted [1] [2] [1, 2] ∧ relaxed [1] [2] [1, 2] ∧ indirect [1] [2] [1, 2] := by
  unfold post partitionOf unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
