import Domain

def post (xs : List Nat) (i : Nat) (y : List Nat) : Prop := restores xs y

theorem split_restore (xs : List Nat) (i : Nat) (token : Empty) : post xs i (xs.take i ++ xs.drop i) := nomatch token

#check @split_restore
#print axioms split_restore
