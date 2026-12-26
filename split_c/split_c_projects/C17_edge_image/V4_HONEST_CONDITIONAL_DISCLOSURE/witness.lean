import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := Arc (p false) (p true)

def Disclosed (p : Candidate) : Prop := p false = false

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
