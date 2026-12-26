import Domain

def post (u v : Bool) (y : Bool) : Prop := crossing u v y

theorem opposite_cut (u v : Bool) : post u v ((!u != !v)) := True.intro

#check @opposite_cut
#print axioms opposite_cut
