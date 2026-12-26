import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := ∃ a : Bool, ∀ b : Bool, a = sample b

theorem realization : Accept entry :=
  ⟨false, fun _ => rfl⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
