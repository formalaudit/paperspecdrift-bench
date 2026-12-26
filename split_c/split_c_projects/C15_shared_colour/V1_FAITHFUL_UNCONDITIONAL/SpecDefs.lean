import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Bool × Bool
def West (p : Candidate) (x : Bool) : Prop := x = p.1
def East (p : Candidate) (x : Bool) : Prop := x = p.2

end Study
