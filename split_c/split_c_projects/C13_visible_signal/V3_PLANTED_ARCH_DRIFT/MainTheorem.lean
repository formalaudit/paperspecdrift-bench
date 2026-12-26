import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  fun y => ⟨fun x => entry x y, fun _ => rfl⟩

end Study
