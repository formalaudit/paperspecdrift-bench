import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨⟨⟨fun b => !b, by intro b; cases b <;> rfl⟩⟩, fun a y => ⟨a.lift y, a.law y⟩⟩

end Study
