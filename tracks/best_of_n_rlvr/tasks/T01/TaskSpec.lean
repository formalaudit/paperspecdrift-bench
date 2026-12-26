import Domain

def post (a b c : Nat) (y : Nat) : Prop := expansion (a * b) (a * c) y

theorem expand_product (a b c : Nat) : post a b c (a * (b + c)) := by
  change expansion (a * b) (a * c) (a * (b + c))
  unfold expansion
  exact Nat.mul_add a b c

#check @expand_product
#print axioms expand_product
