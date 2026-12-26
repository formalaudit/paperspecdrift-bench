import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := SectionMap p → (∀ y : Bool, ∃ x : Bool, p x = y)

end Study
