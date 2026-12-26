import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := cells sample ≤ 6

theorem realization : Accept entry :=
  (by decide : cells entry ≤ 6)

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
