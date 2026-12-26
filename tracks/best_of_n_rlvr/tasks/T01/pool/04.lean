import Domain

def post (a b c : Nat) (y : Nat) : Prop := expansion (a * b) (a * c) y

private theorem auxiliary (a b c : Nat) : post a b c (a * (b + c)) := by
  unfold post expansion
  rw [Nat.mul_add]

theorem expand_product (a b c : Nat) : post a b c (a * (b + c)) := auxiliary a b c

#check @expand_product
#print axioms expand_product
