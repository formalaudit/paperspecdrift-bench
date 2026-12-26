import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  by
    have stepLaw : Preserves entry := fun _ _ _ => rfl
    exact ⟨stepLaw, fun xs => alongRun entry stepLaw (false, false) rfl xs⟩

end Study
