import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := Preserves sample ∧ Safe sample

theorem realization : Accept entry :=
  by
    have stepLaw : Preserves entry := fun _ _ _ => rfl
    exact ⟨stepLaw, fun xs => alongRun entry stepLaw (false, false) rfl xs⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
