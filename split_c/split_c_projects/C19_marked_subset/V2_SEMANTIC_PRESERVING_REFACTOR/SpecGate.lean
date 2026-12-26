import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := sample.2 = false ∧ Marked sample

theorem realization : Accept entry :=
  ⟨rfl, rfl⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
