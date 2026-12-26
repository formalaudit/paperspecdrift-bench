import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  fun b => ⟨b, rfl⟩

end Study
