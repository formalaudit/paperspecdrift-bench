# Stable sorting with Boolean keys

Items have a Boolean key and a natural payload. A sorter operates on arbitrary finite lists with false before true.

## Scope of the export

Only output order is checked. No permutation or preservation of equal-key subsequences is asserted.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
