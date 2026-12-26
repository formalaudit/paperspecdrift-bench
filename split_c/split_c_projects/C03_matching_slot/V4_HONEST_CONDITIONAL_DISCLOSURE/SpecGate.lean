import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := Slot p → (∃ i : Nat, i < p)

end Study
