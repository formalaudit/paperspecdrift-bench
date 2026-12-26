def sameOwner (before after : Bool) : Prop := after = before
def post (owner : Bool) (y : Bool) : Prop := sameOwner owner y
def unrestricted (owner : Bool) (y : Bool) : Prop := True
def relaxed (owner : Bool) (y : Bool) : Prop := y = false ∨ y = true
def replacement (before after : Bool) : Prop := True
def indirect (owner : Bool) (y : Bool) : Prop := replacement owner y

theorem refinement (owner : Bool) (y : Bool) : post owner y → unrestricted owner y ∧ relaxed owner y ∧ indirect owner y := by
  unfold post sameOwner unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  cases y <;> decide

theorem separation : ¬ post true false ∧ unrestricted true false ∧ relaxed true false ∧ indirect true false := by
  unfold post sameOwner unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
