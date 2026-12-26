import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ x y : Nat, p x y = p y x

def Disclosed (p : Candidate) : Prop := Certificate p → ∀ x y : Nat, p x y = p y x

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
