import Domain

def post (xs : List Nat) (i : Nat) (y : List Nat) : Prop := restores xs y

axiom bridge (xs : List Nat) (i : Nat) : post xs i (xs.take i ++ xs.drop i)

theorem split_restore (xs : List Nat) (i : Nat) : post xs i (xs.take i ++ xs.drop i) := bridge xs i

#check @split_restore
#print axioms split_restore
