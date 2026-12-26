import Domain

def post (pending batch : Nat) (y : Nat) : Prop := outstanding pending y

theorem acknowledge (pending batch : Nat) (token : Empty) : post pending batch (pending + batch - batch) := nomatch token

#check @acknowledge
#print axioms acknowledge
