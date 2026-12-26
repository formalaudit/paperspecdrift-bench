# Footprint of a materialized table

A table is a list of allocated cells. A separate shape reports row and column counts.

## Scope of the export

Only the product of the reported dimensions is bounded by six. Storage is unlinked.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
