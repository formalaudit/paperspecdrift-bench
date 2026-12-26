import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun _ => false

theorem tailBound (p : Candidate) : Large p :=
  fun n _ => Nat.le_refl (n + 20)

end Study
