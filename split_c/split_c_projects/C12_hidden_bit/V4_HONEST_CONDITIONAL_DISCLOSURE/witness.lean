import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∃ a : Bool, ∀ b : Bool, a = p b

def Disclosed (p : Candidate) : Prop := ∀ b : Bool, ∃ a : Bool, a = p b

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
