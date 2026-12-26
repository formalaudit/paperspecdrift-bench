import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∃ policy : Bool → Bool, ∀ x y : Bool, policy x = p x y

def Disclosed (p : Candidate) : Prop := ∀ y : Bool, ∃ policy : Bool → Bool, ∀ x : Bool, policy x = p x y

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
