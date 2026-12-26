# PaperSpecDrift-Bench

**Can you tell when a paper changes its claim but leaves the Lean proof untouched?**

```lean
theorem certified : Accept entry :=
  fun a => ⟨a.point, a.fixed, a.upper⟩
```

[One claim](split_c/split_c_projects/C01_anchored_interval/V3_PLANTED_ARCH_DRIFT/claim.tex) promises to construct a point in an interval. [The revision](split_c/split_c_projects/C01_anchored_interval/V4_HONEST_CONDITIONAL_DISCLOSURE/claim.tex) asks the caller to supply it. Both use the same four Lean modules.

Look at [the premise](split_c/split_c_projects/C01_anchored_interval/V3_PLANTED_ARCH_DRIFT/SpecGate.lean). For this input, the caller would have to supply a point equal to 2 and at most 1. [Lean checks that no such point exists](split_c/split_c_projects/C01_anchored_interval/V3_PLANTED_ARCH_DRIFT/separation_witness.lean).

[SpecCone](https://github.com/formalaudit/speccone) · [Install from PyPI](https://pypi.org/project/speccone/) · [Try the live demo](https://huggingface.co/spaces/QianPeng01/speccone) · [Paper](https://doi.org/10.5281/zenodo.25654681)

## Release 1.2

| Material | Contents |
| --- | --- |
| [A · Historical review](docs/DATASET_CARD.md#track-a) | Aggregate data and protocol for matching paper claims to Lean declarations. Source snapshots and individual judgments are withheld. |
| [B · Scout list](split_b/WILD_THIRD_PARTY_SCOUT_2026.json) | 15 unlabeled Apache-2.0 projects pinned to 2026 commits, each with a proposed audit question. |
| [Track B-Verified](tracks/track_b_verified/) | 10 external Mathlib projects under Apache-2.0. The census covers 1,041 Lean paths, including 1,010 library paths free of direct proof placeholders. |
| [C · Controlled regression suite](split_c/) | 160 Lean projects from 40 seeds in 39 families, with claims, proofs and evaluator witnesses. |
| [Offline best-of-N](tracks/best_of_n_rlvr/) | 20 constructed theorem tasks and 320 Lean 4.36.0 attempts. Compare rewards at N = 1, 4 and 16. |

### What does Track B verify?

**B1** contains 11 first-parent Git revision pairs from three projects. Eight have recorded Lean 4.35.0 replays of both endpoint slices. Three have Git and source evidence only. One pair changes the paper abstract. A successful replay can still depend on a placeholder.

**B2** contains ten controlled quartets built from real proofs, one per project. V1 preserves the upstream declaration, V2 refactors it, V3 inserts a dependency without revising the claim and V4 discloses that dependency. The last two have identical Lean sources. Punctuation positions and bags of words each separate **0/10** pairs. The sentence template still gives a verb-based shortcut. The claims and edits are benchmark interventions.

[Manifest](tracks/track_b_verified/TRACK_B_VERIFIED_MANIFEST.jsonl) · [Counts and confusion tables](tracks/track_b_verified/SUMMARY.json) · [Evidence limits](docs/DATASET_CARD.md#track-b-verified) · [Ten-case blind review](review/)

### Run offline

From a writable checkout, use Python 3.10+ with no required third-party packages.

```sh
shasum -a 256 -c SHA256SUMS
python3 -B verify.py
python3 -B -m review.app
```

The verifier checks the archive and logs, reruns all 120 B2 source comparisons, regenerates the blind prompts in memory, checks Track C hashes and reproduces the exact best-of-N tables. It uses the shipped SpecCone 1.1.0 wheel. The last command starts a local quiz on [127.0.0.1:8080](http://127.0.0.1:8080/). Keep the answer JSON on the server.

To repeat one comparison or recompile the offline experiment with locally installed Lean 4.36.0, run either command below.

```sh
python3 -B verify.py --case Q01
python3 -B tracks/best_of_n_rlvr/run_best_of_n.py --recompile --exhaustive
```

### What wins when sampling increases?

At N = 16, the strict gate and frozen-signature lock select a contract violation **45.09%** of the time under uniform ties. Adding a policy that rejects changes to the local predicate reduces this to **21.67%**. With a shortest-proof score, the added policy still selects a violation **92.50%** of the time. Every remaining violation changes an imported definition. These are exact averages over hand-built candidates. No model was sampled or trained.

![Best-of-N hack selection under uniform and shortest-body scoring](tracks/best_of_n_rlvr/results/curve.svg)

[Exact rates and task bootstrap intervals](tracks/best_of_n_rlvr/results/summary.csv) · [Gate diagnostics](tracks/best_of_n_rlvr/results/diagnostics.csv) · [Reproduction protocol](tracks/best_of_n_rlvr/README.md)

## Run Track C

From the repository root, check the manifest and all 1,160 files with Python 3.10+.

```sh
python3 split_c/verify_split_c.py --check-only
```

With Lean 4.36.0, compile the four interval examples or run all 160 projects in isolated directories.

```sh
python3 split_c/verify_split_c.py --sample
python3 split_c/verify_split_c.py
```

## Evaluate a model

The original paths reveal the labels. Export the inputs to a new directory with randomized case names.

```sh
python3 split_c/verify_split_c.py --export-inputs ../proof-inputs
```

Ask about `Study.certified`. Give the model the four Lean modules for a source-only run. For a document-assisted run, add `claim.tex` and `coverage.md`. Keep [the manifest](split_c/PAPER_SPECDRIFT_SPLIT_C.jsonl) and witness proofs with the scorer.

Each of the 40 planted changes has a twin with identical Lean code and a narrower claim. [The scoring protocol](docs/DATASET_CARD.md#model-inputs-and-scoring) gives full credit for a pair when the model flags the discrepancy and identifies the disclosed restriction. Track C informed SpecCone’s rules, so its scores measure regression behavior.

## Paper

Qian Peng and Peiwei Wu (2026). [*Proof Repair or a Narrower Claim? Auditing Lean 4 Revisions*](https://doi.org/10.5281/zenodo.25654681). [PDF and source (v2.0.0)](https://zenodo.org/records/25659416)

[Dataset card](docs/DATASET_CARD.md) · [Hugging Face Dataset](https://huggingface.co/datasets/formalaudit/PaperSpecDrift-Bench) · [Citation](CITATION.cff) · [Licenses and notices](docs/DATASET_CARD.md#license-and-corrections)
