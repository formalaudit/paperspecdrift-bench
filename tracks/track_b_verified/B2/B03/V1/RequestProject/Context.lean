-- Local benchmark adaptation of ericlisg/erdos-593-1177-lean at 5dcb6e4906df03f2e4294b21be73b55db7736f5a.
-- Selected declarations and imports. See LICENSE and source attribution.
import Mathlib.SetTheory.Cardinal.Regular
import Mathlib.SetTheory.Cardinal.Cofinality.Ordinal
import Mathlib.Tactic.Convert

-- Legacy spelling in the source, with its Mathlib 4.35 proof.
universe uCompat
open Cardinal in
theorem Ordinal.iSup_lt {α : Type uCompat} {f : α → Cardinal.{uCompat}} {a : Cardinal.{uCompat}}
    (ha : #α < a.ord.cof) (hf : ∀ i, f i < a) : ⨆ i, f i < a :=
  Cardinal.iSup_lt_of_lt_cof_ord ha hf

noncomputable section
open Cardinal Ordinal
universe u
namespace Erdos593


end Erdos593
