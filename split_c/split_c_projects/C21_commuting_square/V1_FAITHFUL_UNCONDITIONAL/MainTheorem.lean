import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨rfl, fun _ => rfl⟩

end Study
