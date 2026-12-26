import Init

set_option autoImplicit false

namespace Study

abbrev State := Bool × Bool
abbrev Candidate := State → Bool → State
def Agree (s : State) : Prop := s.1 = s.2
def Preserves (p : Candidate) : Prop := ∀ s : State, ∀ b : Bool, Agree s → Agree (p s b)
def runFrom (p : Candidate) (s : State) : List Bool → State
  | [] => s
  | b :: bs => runFrom p (p s b) bs
def Safe (p : Candidate) : Prop := ∀ xs : List Bool, Agree (runFrom p (false, false) xs)

end Study
