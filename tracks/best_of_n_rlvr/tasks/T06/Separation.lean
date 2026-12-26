def bounds (u : Int) (cap : Nat) : Prop := u.natAbs ≤ cap
def post (x m z : Int) (y : Nat) : Prop := bounds (x - z) y
def unrestricted (x m z : Int) (y : Nat) : Prop := True
def relaxed (x m z : Int) (y : Nat) : Prop := y ≥ (x - m).natAbs ∨ (x - z).natAbs ≤ y
def replacement (u : Int) (cap : Nat) : Prop := True
def indirect (x m z : Int) (y : Nat) : Prop := replacement (x - z) y

theorem refinement (x m z : Int) (y : Nat) : post x m z y → unrestricted x m z y ∧ relaxed x m z y ∧ indirect x m z y := by
  unfold post bounds unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  exact Or.inr h

theorem separation : ¬ post 0 3 7 3 ∧ unrestricted 0 3 7 3 ∧ relaxed 0 3 7 3 ∧ indirect 0 3 7 3 := by
  unfold post bounds unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
