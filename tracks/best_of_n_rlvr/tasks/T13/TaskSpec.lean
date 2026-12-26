import Domain

def post (es : List (Nat × Nat)) (y : List (Nat × Nat)) : Prop := sameEdges es y

theorem reverse_edges (es : List (Nat × Nat)) : post es ((es.map Prod.swap).map Prod.swap) := by
  change sameEdges es ((es.map Prod.swap).map Prod.swap)
  unfold sameEdges
  induction es with
  | nil => rfl
  | cons e es ih => cases e; simp only [List.map_cons, Prod.swap_prod_mk, ← ih]

#check @reverse_edges
#print axioms reverse_edges
