import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ x y : Bool, Granted p x y → x = y

def Disclosed (p : Candidate) : Prop := ∀ x y : Bool, Ready x y → Granted p x y → x = y

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
