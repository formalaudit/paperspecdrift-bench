# Extending a recurrence to the base cases

A natural sequence models a counter. Its specified values at indices zero and one are 0 and 1.

## Scope of the export

Coverage includes both initial values and the recurrence adding one from each positive index to the next.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
