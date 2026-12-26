import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨fun x => !x, fun _ _ => rfl⟩

end Study
