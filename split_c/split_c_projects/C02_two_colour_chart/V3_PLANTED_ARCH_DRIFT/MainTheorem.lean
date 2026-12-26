import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  fun a => ⟨a.centre, a.pin⟩

end Study
