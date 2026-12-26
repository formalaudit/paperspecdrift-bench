import SpecGate

set_option autoImplicit false

namespace Study

theorem certified : Accept entry :=
  by intro n hn; change n / n = normalized n; unfold normalized; rw [if_neg hn]

end Study
