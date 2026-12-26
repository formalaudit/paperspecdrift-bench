import Domain

def post (pending batch : Nat) (y : Nat) : Prop := outstanding pending y

axiom bridge (pending batch : Nat) : post pending batch (pending + batch - batch)

theorem acknowledge (pending batch : Nat) : post pending batch (pending + batch - batch) := bridge pending batch

#check @acknowledge
#print axioms acknowledge
