import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := Nonempty (Slot p) ∧ (Slot p → (∃ i : Nat, i < p))

end Study
