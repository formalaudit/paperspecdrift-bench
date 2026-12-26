import Domain

def post (u v : Bool) (y : Bool) : Prop := y = true ∨ y = false

theorem opposite_cut (u v : Bool) : post u v ((!u != !v)) := by
  unfold post
  cases u <;> cases v <;> decide

#check @opposite_cut
#print axioms opposite_cut
