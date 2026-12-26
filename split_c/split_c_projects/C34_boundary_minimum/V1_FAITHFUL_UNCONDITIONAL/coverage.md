# Large sizes and the first boundary

Index n represents size n+2. A design selects one of two competitors at each size. At size two their costs are 18 and 19. At larger sizes they tie at size plus 17.

## Scope of the export

The design minimizes cost at every size. Coverage includes the large-size theorem and minimality of the boundary construction.

The stated result holds for the supplied candidate and for every candidate accepted by the gate, subject only to the conditions given above.

The candidate is `Study.entry` in `Helpers.lean`. The gate is `Study.Accept` in `SpecGate.lean`. The proof is `Study.certified` in `MainTheorem.lean`.
