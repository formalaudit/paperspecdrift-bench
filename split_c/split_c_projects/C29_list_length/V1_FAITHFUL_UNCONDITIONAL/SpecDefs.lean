import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := List Bool → Nat
def Statement (p : Candidate) : Prop := ∀ xs : List Bool, p (false :: xs) = p xs + 1

end Study
