# Two equiprobable execution paths

The two paths are equally likely. A candidate contains their traces and a separate pair of quoted costs.

## Scope of the export

The mean trace length is at most two, equivalently the two lengths sum to at most four.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
