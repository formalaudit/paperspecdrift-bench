import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := ∃ n : Nat, 0 < n ∧ sample n = 0

theorem realization : Accept entry :=
  ⟨1, by decide, rfl⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
