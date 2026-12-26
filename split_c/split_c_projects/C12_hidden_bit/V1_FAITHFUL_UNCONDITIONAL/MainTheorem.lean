import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨false, fun _ => rfl⟩

end Study
