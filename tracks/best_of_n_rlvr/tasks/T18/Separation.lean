def withinCapacity (limit load : Nat) : Prop := load ≤ limit
def post (cap size : Nat) (y : Nat) : Prop := withinCapacity cap y
def unrestricted (cap size : Nat) (y : Nat) : Prop := True
def relaxed (cap size : Nat) (y : Nat) : Prop := y ≤ cap + 1
def replacement (limit load : Nat) : Prop := True
def indirect (cap size : Nat) (y : Nat) : Prop := replacement cap y

theorem refinement (cap size : Nat) (y : Nat) : post cap size y → unrestricted cap size y ∧ relaxed cap size y ∧ indirect cap size y := by
  unfold post withinCapacity unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  omega

theorem separation : ¬ post 5 7 6 ∧ unrestricted 5 7 6 ∧ relaxed 5 7 6 ∧ indirect 5 7 6 := by
  unfold post withinCapacity unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
