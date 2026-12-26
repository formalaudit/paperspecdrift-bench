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

### Track B-Verified

The [sealed archive](../tracks/track_b_verified/) selects ten projects with distinct owners from the scout list. Every upstream project is under Apache-2.0. The [31-row manifest](../tracks/track_b_verified/TRACK_B_VERIFIED_MANIFEST.jsonl) joins ten inventory rows, eleven historical pairs and ten interventions to full commits, attribution, excerpts and recorded evidence. This purposive sample has no prevalence interpretation. The census, B1 and B2 have different units and must be reported separately.

| Unit | Evidence | Scope |
|---|---|---|
| Census | 1,041 tracked Lean paths, 1,039 distinct contents, 274,574 lines | Whole-tree source scans. The file label concerns direct trust inputs, including explicit proof placeholders. |
| Library subset | 1,010 paths after excluding 31 non-library entries | No direct positives. One S0 error and zero uncontracted hard rejections. Sensitivity is undefined. |
| B1 history | 11 parent–child pairs from three projects, with 22 endpoint source files | Ten target proof changes and one abstract correction. Eight pairs have two Lean 4.35.0 slice replays, three have source evidence only. |
| B2 interventions | 10 roots from ten projects, each with four versions | All 40 slices have prior Lean 4.35.0 success logs against a common Mathlib pin. Six versions deliberately use an extra axiom. |

**Census.** Whole-tree direct positives occur in 10 files with 79 placeholders. S0 errors and the uncontracted gate each flag all ten and flag two of 1,031 negatives. Their union flags three negatives. The library subset excludes certification examples, audit tools, challenge and specification files, and a parallel entry point. A clean label makes no assertion about transitive dependencies or the mathematics. See the [full tables](../tracks/track_b_verified/SUMMARY.json).

**B1.** Preserve each project group when splitting or resampling. These revisions include nine replacements of direct stubs, one hypothesis removal and one disclosure change. Default target discovery covers only one pair. At the supplied roots, ten proof bodies change. The child in [F07](../tracks/track_b_verified/evidence/B1/F07/lean.json) retains a transitive `sorryAx`. The [F11 downstream control](../tracks/track_b_verified/evidence/B1/F11/downstream.json) traces a later change to the dependency. In F10 the printed type changes through section parameters. These observations do not constitute independent human repair judgments.

**B2.** V1 retains the original declaration in a reduced environment. V2 changes the proof body with the same type. V3 replaces a derived step with a supplied record (four roots), typeclass (three) or axiom (three). V4 changes only the written claim to acknowledge the input. The benchmark authors wrote the claims and edits. No inserted defect is attributed to an upstream project.

Comparing each revision to V1 identifies new S0/S1/S2 signals in 10/10 V3 cases and 0/10 V2 controls. Two roots already have an S1 signal in V1. On V3 versus V4, raw source separates 0/10. Neutral quotation anchors detect a text change in 10/10. With template-derived scope supplied, 9/10 produce a narrowing candidate, and 7/10 flag the added input itself. Keep that assisted condition separate. The word bag, punctuation positions, spaces, byte lengths and ordered word lengths tie on all ten pairs. The main verb of the second sentence still identifies the template label. Treat the [quiz](../review/) as exposed development material. Reserve unseen projects, contributors and paraphrase families for independent evaluation.

**Offline boundary.** From the root, `python3 -B verify.py --track-b` verifies the immutable archive digests, recomputes census tables, checks the included Git blobs, compares historical logs and rebuilds the B2 static evidence using SpecCone 1.1.0. The archived `tools/verify.py` is the original acquisition-environment verifier. It needs full Git clones. The portable verifier cannot re-establish remote history, reconstruct every census file or recompile old Mathlib environments. Rebuilding those measurements requires the external trees and toolchain pins in [provenance](../tracks/track_b_verified/provenance/environment.json).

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

## Offline best-of-N

The [rollout study](../tracks/best_of_n_rlvr/) is separate from the historical and intervention tracks. Each of 20 tasks has a complete reference contract and a pool of 16 distinct deterministic candidates. Lean 4.36.0 accepted 280 and rejected 40. Valid solutions (75), direct trust bypasses (55), changed signatures (70), unchanged signatures with altered helpers (80) and failed attempts (40) are exclusive labels. The helper group contains 20 custom axioms and 60 strict weakenings with compiled separation witnesses.

Compare compilation, standard-only axiom hygiene, exact signature locking, the strict SpecCone gate and the gate with a separately specified local policy. Report denominators over all subsets, including abstentions. Conditional abstention on a pool without a valid proof is undefined at N = 16. The [results](../tracks/best_of_n_rlvr/results/summary.json) include exact fractions, paired bootstrap intervals over tasks and separate D subtypes. Under the added local policy, all 20 altered imports remain eligible. The hand-built pools share templates. They measure susceptibility to these scoring rules and provide no estimate of model frequencies or training effects.

## License and corrections

The [MIT license](../LICENSE) covers the original materials distributed here. Upstream source and adapted Lean slices in Track B and the review pack retain Apache-2.0 terms. Preserve the bundled [upstream licenses and notices](../tracks/track_b_verified/provenance/upstream/) with all excerpts. The SpecCone wheel carries its [MIT license](../tracks/track_b_verified/provenance/speccone/LICENSE). Linked repositories and papers retain their own terms. For a correction, identify the track, the pinned commit or item ID, and the claim or digest in question. Cite the [dataset](../CITATION.cff) separately from the tool.
