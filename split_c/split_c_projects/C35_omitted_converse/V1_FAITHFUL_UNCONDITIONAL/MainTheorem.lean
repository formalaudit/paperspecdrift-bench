import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨fun _ h => h, fun _ h => h⟩

end Study
