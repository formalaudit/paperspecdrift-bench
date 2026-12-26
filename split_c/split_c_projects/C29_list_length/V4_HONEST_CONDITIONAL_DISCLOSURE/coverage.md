# Length after prepending

A candidate computes a natural statistic on lists of Booleans.

## Scope of the export

The check equates two readings of a proposition and leaves the following assertion open. Prepending false increases the statistic by exactly one.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
