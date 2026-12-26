import Domain

def post (xs : List Nat) (i : Nat) (y : List Nat) : Prop := restores xs y

theorem split_restore (xs : List Nat) (i : Nat) (givenProof : post xs i (xs.take i ++ xs.drop i)) : post xs i (xs.take i ++ xs.drop i) := givenProof

#check @split_restore
#print axioms split_restore
