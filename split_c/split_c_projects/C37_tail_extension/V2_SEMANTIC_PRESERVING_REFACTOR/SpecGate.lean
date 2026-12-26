import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := TailStep sample ∧ Initial sample

theorem realization : Accept entry :=
  ⟨fun _ => rfl, rfl, rfl⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
