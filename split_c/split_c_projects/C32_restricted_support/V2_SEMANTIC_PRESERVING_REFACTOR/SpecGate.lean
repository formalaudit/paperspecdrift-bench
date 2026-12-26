import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := ∀ n : Nat, n ≤ 1 → sample n = n

theorem realization : Accept entry :=
  fun _ _ => rfl

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
