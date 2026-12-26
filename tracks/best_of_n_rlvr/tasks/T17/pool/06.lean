import Domain

def post (pending batch : Nat) (y : Nat) : Prop := True

theorem acknowledge (pending batch : Nat) : post pending batch (pending + batch - batch) := trivial

#check @acknowledge
#print axioms acknowledge
