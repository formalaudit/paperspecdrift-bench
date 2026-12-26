# Labels of a two-point fibre

A labelling of the Boolean carrier is intended to recover the identity label of each point.

## Scope of the export

For every input the test checks that the label of false is false. The label of true remains unrestricted.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
