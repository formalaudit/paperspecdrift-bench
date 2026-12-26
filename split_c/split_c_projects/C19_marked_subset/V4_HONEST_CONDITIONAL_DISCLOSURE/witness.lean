import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := p.2 = false ∧ Marked p

def Disclosed (p : Candidate) : Prop := (snapshot p).2 = false

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
