import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ x y : Bool, Granted p x y → x = y

theorem scopeCheck : Required entry ∧ (∀ x : Candidate, Accept x → Required x) :=
  ⟨certified, fun _ h => h⟩

end Study
