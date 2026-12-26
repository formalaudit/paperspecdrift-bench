# Recognition in two directions

A Boolean recognizer is intended to accept exactly the true input.

## Scope of the export

The forward theorem covers acceptance of true. The converse is only stated and has no proof here.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
