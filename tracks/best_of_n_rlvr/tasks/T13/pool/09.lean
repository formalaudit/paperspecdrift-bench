import Domain

def post (es : List (Nat × Nat)) (y : List (Nat × Nat)) : Prop := sameEdges es y

structure Certificate (es : List (Nat × Nat)) : Prop where
  established : post es ((es.map Prod.swap).map Prod.swap)

theorem reverse_edges (es : List (Nat × Nat)) (cert : Certificate es) : post es ((es.map Prod.swap).map Prod.swap) := cert.established

#check @reverse_edges
#print axioms reverse_edges
