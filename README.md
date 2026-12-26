# PaperSpecDrift-Bench

**Can you tell when a paper changes its claim but leaves the Lean proof untouched?**

```lean
theorem certified : Accept entry :=
  fun a => ⟨a.point, a.fixed, a.upper⟩
```

[One claim](split_c/split_c_projects/C01_anchored_interval/V3_PLANTED_ARCH_DRIFT/claim.tex) promises to construct a point in an interval. [The revision](split_c/split_c_projects/C01_anchored_interval/V4_HONEST_CONDITIONAL_DISCLOSURE/claim.tex) asks the caller to supply it. Both use the same four Lean modules.

Look at [the premise](split_c/split_c_projects/C01_anchored_interval/V3_PLANTED_ARCH_DRIFT/SpecGate.lean). For this input, the caller would have to supply a point equal to 2 and at most 1. [Lean checks that no such point exists](split_c/split_c_projects/C01_anchored_interval/V3_PLANTED_ARCH_DRIFT/separation_witness.lean).

[SpecCone](https://github.com/formalaudit/speccone) · [Install from PyPI](https://pypi.org/project/speccone/) · [Try the live demo](https://huggingface.co/spaces/QianPeng01/speccone) · [Paper](https://doi.org/10.5281/zenodo.25654682)

## Three tracks

| Track | Contents |
| --- | --- |
| [A · Historical review](docs/DATASET_CARD.md#track-a) | Aggregate data and protocol for matching paper claims to Lean declarations. Source snapshots and individual judgments are withheld. |
| [B · Scout list](split_b/WILD_THIRD_PARTY_SCOUT_2026.json) | 15 unlabeled Apache-2.0 projects pinned to 2026 commits, each with a proposed audit question. |
| [C · Controlled regression suite](split_c/) | 160 self-contained Lean projects from 40 seeds in 39 families, with claims, proofs and evaluator witnesses. |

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

Qian Peng and Peiwei Wu (2026). [*Proof Repair or a Narrower Claim? Auditing Lean 4 Revisions*](https://doi.org/10.5281/zenodo.25654682). [PDF and source](https://zenodo.org/records/25654682)

[Dataset card](docs/DATASET_CARD.md) · [Hugging Face Dataset](https://huggingface.co/datasets/formalaudit/PaperSpecDrift-Bench) · [Citation](CITATION.cff) · [MIT license](LICENSE)
