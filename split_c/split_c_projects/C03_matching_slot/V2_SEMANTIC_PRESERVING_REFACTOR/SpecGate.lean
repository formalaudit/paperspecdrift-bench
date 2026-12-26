import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := Nonempty (Slot sample) ∧ (Slot sample → (∃ i : Nat, i < sample))

theorem realization : Accept entry :=
  ⟨⟨⟨⟨1, by decide⟩⟩⟩, fun a => ⟨a.index.val, a.index.isLt⟩⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
