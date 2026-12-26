import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨⟨true, rfl⟩, fun _ _ hx hy => hx.trans hy.symm⟩

end Study
