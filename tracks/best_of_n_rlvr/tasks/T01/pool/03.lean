import Domain

def post (a b c : Nat) (y : Nat) : Prop := expansion (a * b) (a * c) y

theorem expand_product (a b c : Nat) : post a b c (a * (b + c)) := by
  unfold post expansion
  induction c with
  | zero => simp
  | succ c ih => simp only [← Nat.add_assoc, Nat.mul_succ, ih]

#check @expand_product
#print axioms expand_product
