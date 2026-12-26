import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := Nonempty (Chart sample Bool) ∧ (Chart sample Bool → (∃ c : Bool, sample = true → ∀ x : Bool, x = c))

theorem realization : Accept entry :=
  ⟨⟨⟨false, fun h => False.elim ((by decide : false ≠ true) h)⟩⟩, fun a => ⟨a.centre, a.pin⟩⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
