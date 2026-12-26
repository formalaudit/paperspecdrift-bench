import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := Nonempty (Edge sample) ∧ (Edge sample → false ≠ sample)

theorem realization : Accept entry :=
  ⟨⟨⟨false, rfl, by decide⟩⟩, fun a h => a.separated (a.sourceEq.trans h)⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
