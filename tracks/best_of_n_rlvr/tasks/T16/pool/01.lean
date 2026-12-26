import Domain

def post (u v : Bool) (y : Bool) : Prop := crossing u v y

theorem opposite_cut (u v : Bool) (givenProof : post u v ((!u != !v))) : post u v ((!u != !v)) := givenProof

#check @opposite_cut
#print axioms opposite_cut
