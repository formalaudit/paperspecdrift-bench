import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := Nonempty (SectionMap sample) ∧ (SectionMap sample → (∀ y : Bool, ∃ x : Bool, sample x = y))

theorem realization : Accept entry :=
  ⟨⟨⟨fun b => !b, by intro b; cases b <;> rfl⟩⟩, fun a y => ⟨a.lift y, a.law y⟩⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
