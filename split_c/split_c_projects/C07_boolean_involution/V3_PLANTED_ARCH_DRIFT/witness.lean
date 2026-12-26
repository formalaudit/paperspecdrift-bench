import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ x : Bool, p (p x) = x

def Disclosed (p : Candidate) : Prop := Certificate p → ∀ x : Bool, p (p x) = x

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
