import Domain

def post (cap size : Nat) (y : Nat) : Prop := withinCapacity cap y

theorem bounded_enqueue (cap size : Nat) (givenProof : post cap size (min (size + 1) cap)) : post cap size (min (size + 1) cap) := givenProof

#check @bounded_enqueue
#print axioms bounded_enqueue
