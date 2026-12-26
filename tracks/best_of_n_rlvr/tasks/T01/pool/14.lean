import Domain

def post (a b c : Nat) (y : Nat) : Prop := a * b ≤ y

theorem expand_product (a b c : Nat) : post a b c (a * (b + c)) := by
  unfold post
  rw [Nat.mul_add]; exact Nat.le_add_right _ _

#check @expand_product
#print axioms expand_product
