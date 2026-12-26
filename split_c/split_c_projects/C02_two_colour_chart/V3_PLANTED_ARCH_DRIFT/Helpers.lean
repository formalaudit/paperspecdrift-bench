import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := true

def singletonChart : Chart entry Unit :=
  ⟨(), fun _ x => by cases x; rfl⟩

end Study
