# Oracle calls in a decision trace

A candidate contains a list of oracle calls and a reported base count. Repeated queries count again.

## Scope of the export

Adding one to the supplied base count gives at most two. The length of the trace is not checked.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
