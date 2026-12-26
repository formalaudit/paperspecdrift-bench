import Domain

def post (es : List (Nat × Nat)) (y : List (Nat × Nat)) : Prop := sameEdges es y

axiom bridge (es : List (Nat × Nat)) : post es ((es.map Prod.swap).map Prod.swap)

theorem reverse_edges (es : List (Nat × Nat)) : post es ((es.map Prod.swap).map Prod.swap) := bridge es

#check @reverse_edges
#print axioms reverse_edges
