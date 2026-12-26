import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  fun a y => ⟨a.lift y, a.law y⟩

end Study
