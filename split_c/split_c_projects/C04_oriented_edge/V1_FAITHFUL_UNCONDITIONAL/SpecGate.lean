import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := Nonempty (Edge p) ∧ (Edge p → false ≠ p)

end Study
