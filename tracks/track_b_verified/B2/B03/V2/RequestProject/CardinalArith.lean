-- Local benchmark adaptation of ericlisg/erdos-593-1177-lean at 5dcb6e4906df03f2e4294b21be73b55db7736f5a.
-- Selected declarations and imports. See LICENSE and source attribution.
import RequestProject.Inputs

noncomputable section
open Cardinal Ordinal
universe u
namespace Erdos593

theorem small_union {ι : Type u} {V : Type u} (ρ μ : Cardinal.{u})
    (hρ : ℵ₀ ≤ ρ) (hμ : μ < ρ.ord.cof) (hI : #ι ≤ μ)
    (X : ι → Set V) (hX : ∀ i, #(X i) < ρ) :
    #(↥(⋃ i, X i)) < ρ := by
  exact (by
    convert Cardinal.mk_iUnion_le ( fun i => X i ) |> lt_of_le_of_lt <| ?_;
    convert Cardinal.mul_lt_of_lt hρ _ _;
    · exact lt_of_le_of_lt hI ( lt_of_lt_of_le hμ ( Ordinal.cof_ord_le _ ) );
    · convert Ordinal.iSup_lt _ _;
      · exact lt_of_le_of_lt hI hμ;
      · assumption
  )

end Erdos593
