-- Local benchmark adaptation of ericlisg/erdos-593-1177-lean at 5dcb6e4906df03f2e4294b21be73b55db7736f5a.
-- Selected declarations and imports. See LICENSE and source attribution.
import RequestProject.Context

noncomputable section
open Cardinal Ordinal
universe u
namespace Erdos593

structure IndexBound (ι : Type u) (ρ : Cardinal.{u}) : Prop where
  below : #ι < ρ

end Erdos593
