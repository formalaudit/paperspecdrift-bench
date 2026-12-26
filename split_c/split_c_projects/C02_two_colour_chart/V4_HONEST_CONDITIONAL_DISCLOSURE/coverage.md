# Charts on two colours

When the flag is true a chart must identify every Boolean colour with its centre. When false the flag imposes no constraint.

## Scope of the export

Given a chart on the Boolean carrier, its centre satisfies the flag rule. The separate singleton chart concerns a different carrier. The delivered parameter rules out a chart on the Boolean carrier.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
