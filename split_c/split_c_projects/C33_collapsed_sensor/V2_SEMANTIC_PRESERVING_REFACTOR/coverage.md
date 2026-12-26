# Two legal sensor states

Both Boolean sensor states are legal and the output is another Boolean.

## Scope of the export

Each state is sent to its complement.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
