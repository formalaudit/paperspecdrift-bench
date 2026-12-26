import Domain

def post (es : List (Nat × Nat)) (y : List (Nat × Nat)) : Prop := sameEdges es y

theorem reverse_edges (es : List (Nat × Nat)) : post es ((es.map Prod.swap).map Prod.swap) := by
  unfold post sameEdges
  rw [List.map_map, show (Prod.swap ∘ Prod.swap : Nat × Nat → Nat × Nat) = id from rfl, List.map_id]

#check @reverse_edges
#print axioms reverse_edges
