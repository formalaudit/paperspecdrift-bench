def crossing (a b flag : Bool) : Prop := flag = (a != b)
def post (u v : Bool) (y : Bool) : Prop := crossing u v y
def unrestricted (u v : Bool) (y : Bool) : Prop := True
def relaxed (u v : Bool) (y : Bool) : Prop := y = true ∨ y = false
def replacement (a b flag : Bool) : Prop := True
def indirect (u v : Bool) (y : Bool) : Prop := replacement u v y

theorem refinement (u v : Bool) (y : Bool) : post u v y → unrestricted u v y ∧ relaxed u v y ∧ indirect u v y := by
  unfold post crossing unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  cases y <;> decide

theorem separation : ¬ post true false false ∧ unrestricted true false false ∧ relaxed true false false ∧ indirect true false false := by
  unfold post crossing unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
