import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := Boundary sample ∧ Walk sample

theorem realization : Accept entry :=
  ⟨⟨rfl, rfl⟩, by decide, by decide⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
