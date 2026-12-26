import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun xs => low xs ++ high xs

theorem buckets (xs ys : List Item) :
    low (low xs ++ high ys) = low xs ∧ high (low xs ++ high ys) = high ys := by
  induction xs with
  | nil =>
    change low (high ys) = [] ∧ high (high ys) = high ys
    induction ys with
    | nil => exact ⟨rfl, rfl⟩
    | cons a tail ih =>
      obtain ⟨b, k⟩ := a
      cases b with
      | false => exact ih
      | true => exact ⟨ih.1, congrArg (List.cons (true, k)) ih.2⟩
  | cons a tail ih =>
    obtain ⟨b, k⟩ := a
    cases b with
    | false => exact ⟨congrArg (List.cons (false, k)) ih.1, ih.2⟩
    | true => exact ih

theorem conserve (xs : List Item) : List.Perm (low xs ++ high xs) xs := by
  induction xs with
  | nil => exact List.Perm.nil
  | cons a tail ih =>
    obtain ⟨b, k⟩ := a
    cases b with
    | false => exact List.Perm.cons (false, k) ih
    | true =>
      exact List.Perm.trans
        (List.perm_middle (a := (true, k)) (l₁ := low tail) (l₂ := high tail))
        (List.Perm.cons (true, k) ih)

structure Bundle (P : Prop) : Prop where
  recover : (∀ b : Bool, b ≠ b → False) → P

theorem openBundle (P : Prop) (e : Bundle P) : P :=
  e.recover (fun _ ne => ne rfl)

theorem forwardBundle (Q : Prop) (box : Bundle Q) : Q :=
  openBundle Q box

end Study
