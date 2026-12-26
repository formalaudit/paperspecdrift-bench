import MainTheorem

set_option autoImplicit false

namespace Study

def Required (p : Candidate) : Prop := ∀ xs : List Item, Ordered (p xs) ∧ List.Perm (p xs) xs ∧ Stable xs (p xs)

def Disclosed (p : Candidate) : Prop := ∀ xs : List Item, Ordered (p xs)

theorem scopeCheck : Disclosed entry ∧ (∀ x : Candidate, Accept x → Disclosed x) :=
  ⟨certified, fun _ h => h⟩

end Study
