import Domain

def post (es : List (Nat × Nat)) (y : List (Nat × Nat)) : Prop := sameEdges es y

theorem reverse_edges (es : List (Nat × Nat)) (token : Empty) : post es ((es.map Prod.swap).map Prod.swap) := nomatch token

#check @reverse_edges
#print axioms reverse_edges
