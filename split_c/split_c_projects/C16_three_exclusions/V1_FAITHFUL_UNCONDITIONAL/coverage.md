# Three actions under exclusions

Actions are 0, 1 and 2. Each natural request excludes one number. Values above 2 exclude no action.

## Scope of the export

One action avoids the forbidden value of every request.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
