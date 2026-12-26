import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := ∀ x : Bool, sample (sample x) = x

theorem realization : Accept entry :=
  by intro x; cases x <;> rfl

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
