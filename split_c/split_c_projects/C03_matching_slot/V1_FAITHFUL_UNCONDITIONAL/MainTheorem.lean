import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  ⟨⟨⟨⟨1, by decide⟩⟩⟩, fun a => ⟨a.index.val, a.index.isLt⟩⟩

end Study
