# Commutation with a colour flip

A square has two Boolean maps across its rows and colour negation down both columns.

## Scope of the export

The top map fixes false and both routes around the square agree at every point.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
