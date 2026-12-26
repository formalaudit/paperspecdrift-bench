import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∃ a : Bool, West p a ∧ East p a

def Disclosed (p : Candidate) : Prop := (∃ a : Bool, West p a) ∧ (∃ a : Bool, East p a)

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
