import Domain

def post (a b c : Nat) (y : Nat) : Prop := expansion (a * b) (a * c) y

theorem expand_product (a b c : Nat) (givenProof : post a b c (a * (b + c))) : post a b c (a * (b + c)) := givenProof

#check @expand_product
#print axioms expand_product
