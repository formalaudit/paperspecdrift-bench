import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := twiceMean sample ≤ 4

theorem realization : Accept entry :=
  (by decide : twiceMean entry ≤ 4)

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
