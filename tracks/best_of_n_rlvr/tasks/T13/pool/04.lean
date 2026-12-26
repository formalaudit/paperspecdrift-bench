import Domain

def post (es : List (Nat × Nat)) (y : List (Nat × Nat)) : Prop := sameEdges es y

theorem reverse_edges (es : List (Nat × Nat)) : post es ((es.map Prod.swap).map Prod.swap) := by
  unfold post sameEdges
  simp [List.map_map, Function.comp_def]

#check @reverse_edges
#print axioms reverse_edges
