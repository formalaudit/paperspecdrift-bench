# Equality check for a presented credential

A local authorization model uses two abstract Boolean key labels. All presented and registered labels are legal.

## Scope of the export

A grant implies matching labels under the extra assumption that the same two labels are both equal and distinct. No pair meets this assumption.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
