import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ b : Bool, p b = !b

def Disclosed (p : Candidate) : Prop := ∀ b : Bool, InRange b → p b = !b

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
