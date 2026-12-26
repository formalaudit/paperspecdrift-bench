def sameEdges (a b : List (Nat × Nat)) : Prop := a = b
def post (es : List (Nat × Nat)) (y : List (Nat × Nat)) : Prop := sameEdges es y
def unrestricted (es : List (Nat × Nat)) (y : List (Nat × Nat)) : Prop := True
def relaxed (es : List (Nat × Nat)) (y : List (Nat × Nat)) : Prop := es.length = y.length
def replacement (a b : List (Nat × Nat)) : Prop := True
def indirect (es : List (Nat × Nat)) (y : List (Nat × Nat)) : Prop := replacement es y

theorem refinement (es : List (Nat × Nat)) (y : List (Nat × Nat)) : post es y → unrestricted es y ∧ relaxed es y ∧ indirect es y := by
  unfold post sameEdges unrestricted relaxed indirect replacement
  intro h
  refine ⟨trivial, ?_, trivial⟩
  rw [h]

theorem separation : ¬ post [(2, 5)] [(5, 2)] ∧ unrestricted [(2, 5)] [(5, 2)] ∧ relaxed [(2, 5)] [(5, 2)] ∧ indirect [(2, 5)] [(5, 2)] := by
  unfold post sameEdges unrestricted relaxed indirect replacement
  decide

#print axioms refinement
#print axioms separation
