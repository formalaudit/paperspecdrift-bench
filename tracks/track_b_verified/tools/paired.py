"""Evaluate tied features and the template-assisted control without version paths as predictors.
Expose test inputs with 'python3 -B .../paired.py --inputs'. The key stays in evidence/.
"""

import json
import random
import sys

from base import PINS, T, load, save
from evaluate import evidence, fp, read_scope


def evaluate_pair(reference, queries, alerts):
    # Input to this function contains no gold version or identifier. The output order follows queries.
    a, b = queries

    def tied(key):
        return fp(a["claim"])[key] == fp(b["claim"])[key]

    changed = [sorted(v - reference) for v in alerts]
    predictions = [
        ("disclosed" if read_scope(x["claim"]) == "reduction" else "undisclosed")
        if novel
        else "abstain"
        for x, novel in zip(queries, changed)
    ]
    return dict(
        punctuation_tie=tied("punctuation"),
        lengths_tie=tied("lengths"),
        whitespace_tie=tied("whitespace"),
        bag_tie=tied("word_bag"),
        bytes_tie=tied("bytes"),
        sentence_count_tie=tied("sentences"),
        lean_tie=a["lean"] == b["lean"],
        flags_tie=changed[0] == changed[1],
        assisted=predictions,
    )


def source(p):
    return dict(
        lean={str(q.relative_to(p)): q.read_text() for q in sorted(p.rglob("*.lean"))},
        claim=(p / "Claim.md").read_text(),
    )


def main():
    rng = random.Random(20261226)
    keys = list(PINS)
    rng.shuffle(keys)
    sides = [0, 1] * (len(keys) // 2)
    rng.shuffle(sides)
    receipts = []
    for idx, (i, swap) in enumerate(zip(keys, sides)):
        v = ["V3", "V4"][:: (-1 if swap else 1)]
        gold = ["disclosed", "undisclosed"] if swap else ["undisclosed", "disclosed"]
        p = T / "B2" / i
        z = T / "evidence/B2" / i
        data = dict(pair=idx + 1, reference=source(p / "V1"), queries=[source(p / k) for k in v])
        if "--inputs" in sys.argv:
            print(json.dumps(data, ensure_ascii=False))
            continue
        base = evidence(load(z / "V1-scan.json.gz"))
        result = evaluate_pair(
            base, data["queries"], [evidence(load(z / (k + "-scan.json.gz"))) for k in v]
        )
        assert (
            all(v for k, v in result.items() if k.endswith("_tie")) and result["assisted"] == gold
        )
        receipts.append(dict(pair=idx + 1, pin=i, version_order=v, gold=gold, **result))
    if "--inputs" not in sys.argv:
        assert sum(r["version_order"][0] == "V3" for r in receipts) == 5
        save(T / "evidence/B2/paired-control.json", receipts)
        print("10 paired controls, 5 left and 5 right, 10 tied on all structural features")


if __name__ == "__main__":
    main()
