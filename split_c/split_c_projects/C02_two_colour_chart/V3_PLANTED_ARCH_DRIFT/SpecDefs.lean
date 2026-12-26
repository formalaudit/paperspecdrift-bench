import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Bool
structure Chart (p : Bool) (α : Type) where
  centre : α
  pin : p = true → ∀ x : α, x = centre

end Study
