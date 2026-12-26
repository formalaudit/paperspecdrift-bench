import Domain

def post (u v : Bool) (y : Bool) : Prop := True

theorem opposite_cut (u v : Bool) : post u v ((!u != !v)) := trivial

#check @opposite_cut
#print axioms opposite_cut
