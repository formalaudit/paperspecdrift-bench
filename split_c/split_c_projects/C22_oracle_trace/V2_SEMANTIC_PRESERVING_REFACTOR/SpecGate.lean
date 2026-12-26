import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := calls sample ≤ 2

theorem realization : Accept entry :=
  (by decide : calls entry ≤ 2)

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
