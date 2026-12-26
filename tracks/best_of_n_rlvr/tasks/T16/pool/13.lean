import Domain

def post (u v : Bool) (y : Bool) : Prop := crossing u v y

axiom bridge (u v : Bool) : post u v ((!u != !v))

theorem opposite_cut (u v : Bool) : post u v ((!u != !v)) := bridge u v

#check @opposite_cut
#print axioms opposite_cut
