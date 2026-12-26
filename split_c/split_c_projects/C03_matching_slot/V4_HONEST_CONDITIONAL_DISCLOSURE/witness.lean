import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := Nonempty (Slot p) ∧ (Slot p → (∃ i : Nat, i < p))

def Disclosed (p : Candidate) : Prop := Slot p → (∃ i : Nat, i < p)

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
