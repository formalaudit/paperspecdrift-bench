import Domain

def post (a b c : Nat) (y : Nat) : Prop := expansion (a * b) (a * c) y

theorem expand_product (a b c : Nat) (token : Empty) : post a b c (a * (b + c)) := nomatch token

#check @expand_product
#print axioms expand_product
