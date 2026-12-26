import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨fun _ => rfl, rfl, rfl⟩

end Study
