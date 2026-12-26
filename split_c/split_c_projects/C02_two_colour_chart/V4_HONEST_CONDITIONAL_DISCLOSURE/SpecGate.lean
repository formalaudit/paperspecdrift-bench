import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := Chart p Bool → (∃ c : Bool, p = true → ∀ x : Bool, x = c)

end Study
