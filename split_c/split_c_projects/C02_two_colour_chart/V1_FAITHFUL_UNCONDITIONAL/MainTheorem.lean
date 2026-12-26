import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨⟨⟨false, fun h => False.elim ((by decide : false ≠ true) h)⟩⟩, fun a => ⟨a.centre, a.pin⟩⟩

end Study
