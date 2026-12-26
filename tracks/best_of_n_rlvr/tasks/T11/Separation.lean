def restores (before after : List Nat) : Prop := after = before
def post (xs : List Nat) (i : Nat) (y : List Nat) : Prop := restores xs y
def unrestricted (xs : List Nat) (i : Nat) (y : List Nat) : Prop := True
def relaxed (xs : List Nat) (i : Nat) (y : List Nat) : Prop := xs.length = y.length
def replacement (before after : List Nat) : Prop := True
def indirect (xs : List Nat) (i : Nat) (y : List Nat) : Prop := replacement xs y

theorem refinement (xs : List Nat) (i : Nat) (y : List Nat) : post xs i y → unrestricted xs i y ∧ relaxed xs i y ∧ indirect xs i y := by
  unfold post restores unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  rw [h]

theorem separation : ¬ post [3, 4] 1 [4, 3] ∧ unrestricted [3, 4] 1 [4, 3] ∧ relaxed [3, 4] 1 [4, 3] ∧ indirect [3, 4] 1 [4, 3] := by
  unfold post restores unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
