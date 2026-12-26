import SpecDefs

set_option autoImplicit false

namespace Study

def entry : Candidate := fun n => Nat.succ n

structure Certificate (p : Candidate) : Prop where
  shifted : ∀ n : Nat, p (0 + n) = (0 + n) + 1

theorem extractAt (f : Candidate) (c : Certificate f) (i : Nat) :
    f (0 + i) = (0 + i) + 1 := c.shifted i

theorem moveAt (f : Candidate) (c : Certificate f) (i : Nat) :
    f i = i + 1 :=
  Eq.rec (motive := fun j _ => f j = j + 1) (extractAt f c i) (Nat.zero_add i)

theorem assemble (f : Candidate) (c : Certificate f) :
    ∀ i : Nat, f i = i + 1 := fun i => moveAt f c i

end Study
