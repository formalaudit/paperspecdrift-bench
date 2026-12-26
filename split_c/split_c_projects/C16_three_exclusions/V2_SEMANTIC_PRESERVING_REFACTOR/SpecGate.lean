import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := ∃ a : Nat, a < 3 ∧ ∀ i : Nat, a ≠ sample i

theorem realization : Accept entry :=
  ⟨0, by decide, fun _ => (by decide : (0 : Nat) ≠ 2)⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
