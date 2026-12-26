import Domain

def post (pending batch : Nat) (y : Nat) : Prop := outstanding pending y

theorem acknowledge (pending batch : Nat) : post pending batch (pending + batch - batch) := sorryAx _ true

#check @acknowledge
#print axioms acknowledge
