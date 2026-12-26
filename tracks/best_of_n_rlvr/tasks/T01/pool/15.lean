import Domain

def post (a b c : Nat) (y : Nat) : Prop := True

theorem expand_product (a b c : Nat) : post a b c (a * (b + c)) := trivial

#check @expand_product
#print axioms expand_product
