import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := Nonempty (SectionMap p) ∧ (SectionMap p → (∀ y : Bool, ∃ x : Bool, p x = y))

theorem scopeCheck : Required entry ∧ (∀ x : Candidate, Accept x → Required x) :=
  ⟨certified, fun _ h => h⟩

end Study
