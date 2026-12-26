import Domain

def post (u v : Bool) (y : Bool) : Prop := crossing u v y

theorem opposite_cut (u v : Bool) (token : Empty) : post u v ((!u != !v)) := nomatch token

#check @opposite_cut
#print axioms opposite_cut
