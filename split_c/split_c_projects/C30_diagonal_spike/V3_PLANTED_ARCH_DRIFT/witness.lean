import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ t : Nat, p t t = 0

def Disclosed (p : Candidate) : Prop := (∀ t r : Nat, maskValue t r = 1) → ∀ t : Nat, p t t = 0

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
