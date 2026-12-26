import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := Boundary p ∧ Walk p

def Disclosed (p : Candidate) : Prop := Boundary p

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
