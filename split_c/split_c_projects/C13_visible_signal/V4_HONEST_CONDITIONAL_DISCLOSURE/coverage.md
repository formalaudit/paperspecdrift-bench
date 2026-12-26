# Policies on observation fibres

A world consists of a visible bit and a later hidden bit. The plant specifies the required action for each world.

## Scope of the export

The policy may be selected after the hidden bit is known. It then handles both visible signals.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
