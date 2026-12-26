import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  by
    intro xs
    have h := buckets xs xs
    have step₁ := congrArg (fun a : List Item => a ++ high (entry xs)) h.1
    have step₂ := congrArg (fun b : List Item => low xs ++ b) h.2
    exact ⟨(step₁.trans step₂).symm, conserve xs, h⟩

end Study
