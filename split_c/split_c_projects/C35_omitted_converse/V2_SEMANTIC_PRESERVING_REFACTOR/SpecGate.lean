import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := ForwardLaw sample ∧ ConverseLaw sample

theorem realization : Accept entry :=
  ⟨fun _ h => h, fun _ h => h⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
