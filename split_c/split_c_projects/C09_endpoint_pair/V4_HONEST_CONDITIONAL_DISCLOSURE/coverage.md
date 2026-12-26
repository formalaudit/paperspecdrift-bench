# Two endpoint constraints

A candidate assigns a natural height to each of two endpoints.

## Scope of the export

Assume one field giving height 0 at false and another giving height 2 at true. The proof pairs these two facts.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
