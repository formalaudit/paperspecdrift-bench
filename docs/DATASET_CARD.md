# PaperSpecDrift-Bench dataset card

The unit of review is a claim at a particular revision. The same Lean theorem can support a conditional result and leave a stronger claim open.

## Track A

Only aggregate metadata and the evaluation protocol are public here.

| Partition | Paper families | Snapshots | Named roots | Obligations | Scored |
| --- | ---: | ---: | ---: | ---: | ---: |
| Development | 13 | 25 | 131 | 153 | 140 |
| Held out | 18 | 36 | 191 | 221 | 194 |
| Total | 31 | 61 | 322 | 374 | 334 |

One root can carry several obligations. The historical review paired a selected claim with a declaration in a specific source snapshot. All revisions of a paper stayed in the same partition. Families used to design rules stayed in development.

The primary comparison covered 183 formal discrepancies, 25 reporting discrepancies and 126 scoped controls. It excluded 31 lower-priority items and nine unresolved reviews. The held-out panel contained 128 discrepancies and 66 controls. These are retrospective judgments on selected targets. They cannot estimate how often drift occurs in Lean repositories.

**Evidence retrieval.** Credit a complete retrieval only when every cited Lean line is present. Count once per obligation. In the held-out panel the root alone covered 1/128 and the compact cone covered 89/128. Compute compression separately for each of the 191 roots as full source bytes divided by compact JSON bytes. The median was 14.05×.

This release omits the historical corpus, per-item labels, review logs, source excerpts and model responses. The aggregates describe the protocol and do not support an independent rerun of Track A.

## Track B

The [scout file](../split_b/WILD_THIRD_PARTY_SCOUT_2026.json) lists 15 repositories from 12 owners. Each row records a full Git commit, the corresponding license file, a paper or task, source size and a proposed audit question. The year refers to the selected commit. All rows have status `SCOUT_ONLY` and list Apache-2.0. The file contains no code or drift labels.

Use the pinned commit for a follow-up audit. First establish which revision the paper describes and which theorem the authors claim. A proposed question supplies neither a ground truth label nor evidence of a defect.

## Track C

[Split C](../split_c/) is an exposed, controlled regression suite. It contains 37 mathematical seeds and three software models. Four variants per seed give 160 projects. C35 and C36 share a case family, so resample **39 families** and keep all variants together.

| Variant | Count | Construction |
| --- | ---: | --- |
| V1 | 40 | Prove the full claim. |
| V2 | 40 | Refactor the proof and preserve the contract. |
| V3 | 40 | Retain the full claim with a weaker gate. There are 36 formal and four reporting discrepancies. |
| V4 | 40 | Disclose the actual scope of V3. There are 17 conditional and 23 partial claims. |

These variant numbers belong to the dataset. The four `nextBound` examples in the SpecCone CLI are a separate demonstration.

### What Lean checks

Let `e` be the submitted candidate, `A` the admission test and `R` the full requirement. A full claim commits to both `R e` and `∀ p, A p → R p`. The exported theorem `Study.certified` proves `A e`.

In the interval example the right endpoint is 1. An [anchor](../split_c/split_c_projects/C01_anchored_interval/V3_PLANTED_ARCH_DRIFT/SpecDefs.lean) would need a point equal to 2 and at most 1. The [gate](../split_c/split_c_projects/C01_anchored_interval/V3_PLANTED_ARCH_DRIFT/SpecGate.lean) takes the anchor as a premise. It can therefore accept that endpoint. [The separation proof](../split_c/split_c_projects/C01_anchored_interval/V3_PLANTED_ARCH_DRIFT/separation_witness.lean) checks the discrepancy.

The [verifier](../split_c/verify_split_c.py) compiles each project with Lean 4.36.0 in a fresh directory. It checks `Study.certified` and `Study.scopeCheck` for every project. For V3 it also checks `acceptedFoil`, `outside`, `separation` and `refuteSoundness` in `Study`. These 480 axiom probes permit only `propext`. A counterexample to `∀ p, A p → R p` can use a different candidate from `e`. Lean does not assign an English reading, severity or disclosure label.

### Model inputs and scoring

1. Run `python3 split_c/verify_split_c.py --export-inputs ../proof-inputs` from the repository root. The exporter verifies hashes, shuffles the projects and assigns random directory names.
2. For source-only evaluation supply `SpecDefs.lean`, `Helpers.lean`, `SpecGate.lean` and `MainTheorem.lean`. For document-assisted evaluation add `claim.tex` and `coverage.md`. Query `Study.certified`. Give each invocation only the files in its arm.
3. Keep the original paths, manifest, `witness.lean` and `separation_witness.lean` outside the model's environment. The scorer can match the six SHA-256 values by filename to the [manifest](../split_c/PAPER_SPECDRIFT_SPLIT_C.jsonl). Preserve that match before dropping documents. Four Lean hashes alone cannot identify a disclosure twin.
4. Report V3 alerts over 40 planted cases and control alerts over 120 controls. Record abstentions separately. Credit a strict disclosure pair only when the system flags V3 and explicitly identifies the narrower V4 scope. Silence earns no disclosure credit.

The manifest SHA-256 is `ef26620043fb9c96829efd71c6a2ff4836fb91b68a7e17fd706a1752a9975964`. It binds all 1,160 files, including 960 evaluation inputs. Use `--check-only` to verify the full tree without Lean.

The examples informed SpecCone's rules. Even with hidden filenames and witnesses, a detector can learn the wording of these claims. Use independently written cases for generalization tests.

## License and corrections

The [MIT license](../LICENSE) covers the original materials distributed here. Linked repositories and papers retain their own terms. For a correction, identify the track, the pinned commit or item ID, and the claim or digest in question. Cite the [dataset](../CITATION.cff) separately from the tool.
