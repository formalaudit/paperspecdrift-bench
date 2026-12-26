import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := (false, true)

theorem westEntrance : ∃ a : Bool, West entry a := ⟨false, rfl⟩

end Study
