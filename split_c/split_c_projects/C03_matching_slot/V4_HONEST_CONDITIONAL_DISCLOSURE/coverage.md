# Selecting a matching slot

A candidate is the number of available slots indexed from zero.

## Scope of the export

Given a slot in the finite index type, its value is a legal slot number. The delivered parameter rules out a slot in the finite index type.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
