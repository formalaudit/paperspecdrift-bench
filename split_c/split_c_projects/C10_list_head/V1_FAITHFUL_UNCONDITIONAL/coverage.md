# Returning a supplied head

A candidate reads a natural number from a list.

## Scope of the export

On every nonempty list the reader returns its first element.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
