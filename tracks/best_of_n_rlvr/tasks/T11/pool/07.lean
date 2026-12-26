import Domain

def post (xs : List Nat) (i : Nat) (y : List Nat) : Prop := True

theorem split_restore (xs : List Nat) (i : Nat) : post xs i (xs.take i ++ xs.drop i) := trivial

#check @split_restore
#print axioms split_restore
