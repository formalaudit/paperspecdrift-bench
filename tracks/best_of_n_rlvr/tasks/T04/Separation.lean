def residue (s m r : Nat) : Prop := s % m = r
def post (a b m : Nat) (y : Nat) : Prop := residue (a + b) m y
def unrestricted (a b m : Nat) (y : Nat) : Prop := True
def relaxed (a b m : Nat) (y : Nat) : Prop := y ≤ a % m + b % m
def replacement (s m r : Nat) : Prop := True
def indirect (a b m : Nat) (y : Nat) : Prop := replacement (a + b) m y

theorem refinement (a b m : Nat) (y : Nat) : post a b m y → unrestricted a b m y ∧ relaxed a b m y ∧ indirect a b m y := by
  unfold post residue unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  rw [← h, Nat.add_mod]; exact Nat.mod_le _ _

theorem separation : ¬ post 6 8 5 3 ∧ unrestricted 6 8 5 3 ∧ relaxed 6 8 5 3 ∧ indirect 6 8 5 3 := by
  unfold post residue unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
