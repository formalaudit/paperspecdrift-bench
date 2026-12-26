# Nonempty batches of parallel queries

A run lists nonempty rounds by their first query and remaining queries. A separate pair reports two phase costs.

## Scope of the export

There are at most three rounds, counted by the outer list.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
