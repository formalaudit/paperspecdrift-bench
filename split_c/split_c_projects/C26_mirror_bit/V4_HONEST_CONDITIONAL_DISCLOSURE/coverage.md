# Reversing a bit

A candidate is a Boolean map.

## Scope of the export

The check equates two readings of a proposition and leaves the following assertion open. At both inputs the returned bit is the complement.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
