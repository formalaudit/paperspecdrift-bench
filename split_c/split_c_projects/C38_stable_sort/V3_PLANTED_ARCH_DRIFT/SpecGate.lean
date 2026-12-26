import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∀ xs : List Item, Ordered (p xs)

end Study
