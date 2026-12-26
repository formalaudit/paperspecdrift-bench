import Helpers

set_option autoImplicit false

namespace Study

def Accept (p : Candidate) : Prop := Protocol p → Preserves p ∧ Safe p

theorem deriveSafety (f : Candidate) (d : Protocol f) : Preserves f ∧ Safe f :=
  ⟨d.stepLaw, fun xs => alongRun f d.stepLaw (false, false) rfl xs⟩

end Study
