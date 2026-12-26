import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := ∀ x y : Bool, Granted sample x y → x = y

theorem realization : Accept entry :=
  fun x y h => of_decide_eq_true (p := x = y) h

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
