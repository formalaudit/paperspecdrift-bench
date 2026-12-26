import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := ∀ x y : Bool, Ready x y → Granted p x y → x = y

end Study
