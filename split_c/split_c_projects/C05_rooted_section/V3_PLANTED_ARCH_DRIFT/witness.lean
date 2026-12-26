import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := Nonempty (SectionMap p) ∧ (SectionMap p → (∀ y : Bool, ∃ x : Bool, p x = y))

def Disclosed (p : Candidate) : Prop := SectionMap p → (∀ y : Bool, ∃ x : Bool, p x = y)

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
