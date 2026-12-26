# A nonloop edge

The first endpoint of a directed edge is false. A candidate supplies its second endpoint.

## Scope of the export

Construct an edge with distinct ends and prove that the second endpoint differs from false.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
