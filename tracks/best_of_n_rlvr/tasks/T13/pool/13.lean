import Domain

def post (es : List (Nat × Nat)) (y : List (Nat × Nat)) : Prop := sameEdges es y

theorem reverse_edges (es : List (Nat × Nat)) (givenProof : post es ((es.map Prod.swap).map Prod.swap)) : post es ((es.map Prod.swap).map Prod.swap) := givenProof

#check @reverse_edges
#print axioms reverse_edges
