# Extending a recurrence to the base cases

A natural sequence models a counter. Its specified values at indices zero and one are 0 and 1.

## Scope of the export

The export covers the recurrence on the positive tail alone. Both initial-value claims are outside the proof.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
