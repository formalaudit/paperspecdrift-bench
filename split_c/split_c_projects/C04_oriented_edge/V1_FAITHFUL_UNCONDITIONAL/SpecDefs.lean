import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Bool
structure Edge (v : Bool) where
  start : Bool
  sourceEq : start = false
  separated : start ≠ v

end Study
