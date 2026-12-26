# Agreement of two replicas

A state contains two Boolean decisions. A transition consumes one Boolean command. Runs start at (false,false) and commands are processed from left to right.

## Scope of the export

Every step preserves agreement from agreeing states, and agreement holds after any finite command list.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
