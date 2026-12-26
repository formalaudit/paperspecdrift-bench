import Init

set_option autoImplicit false

namespace Study

abbrev Candidate := Bool → Bool
structure SectionMap (f : Candidate) where
  lift : Bool → Bool
  law : ∀ x : Bool, f (lift x) = x

end Study
