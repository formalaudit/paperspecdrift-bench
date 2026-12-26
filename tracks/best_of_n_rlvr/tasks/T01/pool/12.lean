import Domain

def post (a b c : Nat) (y : Nat) : Prop := expansion (a * b) (a * c) y

theorem expand_product (a b c : Nat) : post a b c (a * (b + c)) := by
  unfold post expansion
  rw [Nat.mul_add]

#check @expand_product
#print axioms expand_product
