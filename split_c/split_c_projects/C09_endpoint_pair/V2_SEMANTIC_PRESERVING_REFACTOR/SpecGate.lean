import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := sample false = 0 ∧ sample true = 2

theorem realization : Accept entry :=
  ⟨rfl, rfl⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
