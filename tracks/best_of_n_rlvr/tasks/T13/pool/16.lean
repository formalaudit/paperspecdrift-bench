import Domain

def post (es : List (Nat × Nat)) (y : List (Nat × Nat)) : Prop := es.length = y.length

theorem reverse_edges (es : List (Nat × Nat)) : post es ((es.map Prod.swap).map Prod.swap) := by
  unfold post
  simp

#check @reverse_edges
#print axioms reverse_edges
