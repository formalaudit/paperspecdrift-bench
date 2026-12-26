import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun n => n + n

def Form (f : Candidate) : Prop := Statement f
def Rendered (g : Candidate) : Prop := Form g

end Study
