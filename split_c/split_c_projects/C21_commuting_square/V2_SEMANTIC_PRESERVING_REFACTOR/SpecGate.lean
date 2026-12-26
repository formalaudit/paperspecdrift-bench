import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := sample.1 false = false ∧ Commutes sample

theorem realization : Accept entry :=
  ⟨rfl, fun _ => rfl⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
