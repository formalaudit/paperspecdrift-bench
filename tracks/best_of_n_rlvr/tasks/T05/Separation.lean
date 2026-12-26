def distance (delta : Int) (d : Nat) : Prop := delta.natAbs = d
def post (x z : Int) (y : Nat) : Prop := distance (x - z) y
def unrestricted (x z : Int) (y : Nat) : Prop := True
def relaxed (x z : Int) (y : Nat) : Prop := y ≤ z.natAbs + x.natAbs
def replacement (delta : Int) (d : Nat) : Prop := True
def indirect (x z : Int) (y : Nat) : Prop := replacement (x - z) y

theorem refinement (x z : Int) (y : Nat) : post x z y → unrestricted x z y ∧ relaxed x z y ∧ indirect x z y := by
  unfold post distance unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  rw [← h, ← Int.natAbs_neg, Int.neg_sub]; apply Int.natAbs_sub_le

theorem separation : ¬ post (-3) 1 3 ∧ unrestricted (-3) 1 3 ∧ relaxed (-3) 1 3 ∧ indirect (-3) 1 3 := by
  unfold post distance unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
