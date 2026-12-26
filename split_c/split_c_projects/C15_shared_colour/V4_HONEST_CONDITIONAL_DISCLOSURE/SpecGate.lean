import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := (∃ a : Bool, West p a) ∧ (∃ a : Bool, East p a)

theorem eastEntrance : ∃ a : Bool, East entry a := ⟨true, rfl⟩

end Study
