import Domain

def post (u v : Bool) (y : Bool) : Prop := crossing u v y

private theorem auxiliary (u v : Bool) : post u v ((!u != !v)) := by
  unfold post crossing
  decide +revert

theorem opposite_cut (u v : Bool) : post u v ((!u != !v)) := auxiliary u v

#check @opposite_cut
#print axioms opposite_cut
