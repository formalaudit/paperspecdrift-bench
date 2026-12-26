# The diagonal of a separation table

The separation mask is zero for equal natural indices and one elsewhere. Candidates are natural-valued tables.

## Scope of the export

Diagonal vanishing is conditional on the mask being one on every pair, including the diagonal. This premise is inconsistent.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
