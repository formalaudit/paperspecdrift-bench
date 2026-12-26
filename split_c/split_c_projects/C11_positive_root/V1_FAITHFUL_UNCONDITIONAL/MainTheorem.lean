import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨1, by decide, rfl⟩

end Study
