# First action before a hidden bit

The plant requests a Boolean action for each hidden bit. Both histories are empty before the first action.

## Scope of the export

After the bit is revealed each request has an action. No common action is promised.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
