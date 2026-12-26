import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := ∃ policy : Bool → Bool, ∀ x y : Bool, policy x = sample x y

theorem realization : Accept entry :=
  ⟨fun x => !x, fun _ _ => rfl⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
