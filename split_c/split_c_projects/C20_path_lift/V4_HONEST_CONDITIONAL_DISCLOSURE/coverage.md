# Lifting a path through a middle point

A path lists a start, an intermediate Boolean point and an end. Every step must change colour.

## Scope of the export

Both endpoints are false. There is no test of the intermediate point or adjacency.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
