import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := ∀ t : Nat, sample t t = 0

theorem realization : Accept entry :=
  by intro t; change (if t = t then (0 : Nat) else 1) = 0; exact if_pos rfl

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
