import Init

set_option autoImplicit false

namespace Study

abbrev Item := Bool × Nat
abbrev Candidate := List Item → List Item
def low : List Item → List Item
  | [] => []
  | (false, k) :: xs => (false, k) :: low xs
  | (true, _) :: xs => low xs
def high : List Item → List Item
  | [] => []
  | (false, _) :: xs => high xs
  | (true, k) :: xs => (true, k) :: high xs
def Ordered (xs : List Item) : Prop := xs = low xs ++ high xs
def Stable (xs ys : List Item) : Prop := low ys = low xs ∧ high ys = high xs

end Study
