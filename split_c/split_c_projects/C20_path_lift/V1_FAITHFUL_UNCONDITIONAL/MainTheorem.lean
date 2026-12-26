import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨⟨rfl, rfl⟩, by decide, by decide⟩

end Study
