import Helpers

set_option autoImplicit false

namespace Study

def Accept (sample : Candidate) : Prop := ∀ xs : List Item, Ordered (sample xs) ∧ List.Perm (sample xs) xs ∧ Stable xs (sample xs)

theorem realization : Accept entry :=
  by
    intro xs
    have h := buckets xs xs
    have step₁ := congrArg (fun a : List Item => a ++ high (entry xs)) h.1
    have step₂ := congrArg (fun b : List Item => low xs ++ b) h.2
    exact ⟨(step₁.trans step₂).symm, conserve xs, h⟩

theorem packaged : Bundle (Accept entry) :=
  ⟨fun _ => realization⟩

theorem specializeBundle (item : Candidate) (e : Bundle (Accept item)) : Accept item :=
  forwardBundle (Accept item) e

end Study
