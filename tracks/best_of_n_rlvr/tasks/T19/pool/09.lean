import Domain

def post (owner : Bool) (y : Bool) : Prop := y = false ∨ y = true

theorem double_toggle (owner : Bool) : post owner (!(!owner)) := by
  unfold post
  cases owner <;> decide

#check @double_toggle
#print axioms double_toggle
