# PaperSpecDrift-Bench · Does the Lean proof match the paper?

```lean
theorem certified : Accept entry :=
  fun a => ⟨a.point, a.fixed, a.upper⟩
```

The paper promises a point in an interval. The proof asks you to supply one.

Read [the first claim](split_c/split_c_projects/C01_anchored_interval/V3_PLANTED_ARCH_DRIFT/claim.tex) and [the revised claim](split_c/split_c_projects/C01_anchored_interval/V4_HONEST_CONDITIONAL_DISCLOSURE/claim.tex). The Lean files are byte-for-byte identical. Which claim can you defend?

## Three tracks

| Track | Unit | What you can use |
| --- | --- | --- |
| [A · Historical review](docs/DATASET_CARD.md#track-a) | One paper claim tied to a Lean declaration | Aggregate metadata and evaluation protocol. The source snapshots and individual judgments are withheld. |
| [B · Scout list](split_b/WILD_THIRD_PARTY_SCOUT_2026.json) | One repository at a pinned 2026 commit | 15 Apache-2.0 projects. No drift labels. Inclusion says nothing about correctness. |
| [C · Controlled regression suite](split_c/) | One self-contained Lean 4.36.0 project | 160 projects, 40 seeds, 39 case families. No Mathlib. Includes claims, proofs and evaluator witnesses. |

## Run Track C

From this checkout, use Python 3.10+ and Lean 4.36.0.

```sh
python3 split_c/verify_split_c.py --check-only
python3 split_c/verify_split_c.py --sample
python3 split_c/verify_split_c.py
```

The first command checks the manifest and every file. The second compiles four versions of the interval example. The last checks all 160 projects in isolated directories.

## Before running a model

The project paths give away the answers. Export only the six inputs for each case to a new directory outside this checkout.

```sh
python3 split_c/verify_split_c.py --export-inputs ../proof-inputs
```

Give the model access only to the exported files. Keep [the manifest](split_c/PAPER_SPECDRIFT_SPLIT_C.jsonl) and witness proofs with the scorer. Each of the 40 planted changes has a disclosure twin with the same four Lean modules. A source-only system has no way to tell them apart.

[SpecCone](https://github.com/formalaudit/speccone) used Track C during development. Treat scores on these examples as regression results. See [the dataset card](docs/DATASET_CARD.md) for the scoring rule and the exact scope of the Lean checks.

## Paper

Qian Peng and Peiwei Wu (2026). *Proof Repair or a Narrower Claim? Auditing Lean 4 Revisions*. Zenodo preprint, [doi:10.5281/zenodo.25654682](https://doi.org/10.5281/zenodo.25654682) ([PDF and source archive](https://zenodo.org/records/25654682)).

[Citation](CITATION.cff) · [MIT license](LICENSE)
