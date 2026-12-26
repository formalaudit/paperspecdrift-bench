import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∀ xs : List Item, Ordered (p xs) ∧ List.Perm (p xs) xs ∧ Stable xs (p xs)

end Study
