"""A nested probe, excluded from pair counts. F11 changes an upstream lemma of F07."""

from base import T, W, compare, load, save, scan, sha

z = T / "evidence/B1/F11"
a = load(T / "evidence/B1/F07/record.json")
b = load(z / "record.json")
name = a["root"]
ledgers = []
sides = {}
for side in ("parent", "child"):
    d = W / "history/F11" / side
    data = (d / a["path"]).read_bytes()
    assert sha(data) == a["child"]["file_sha256"]
    s = scan(d, roots=[name])
    save(z / (side + "-downstream.json.gz"), s)
    ledgers.append(s["ledger"])
    row = next(r for r in s["ledger"]["rows"] if r["root_name"] == name)
    sides[side] = dict(
        target_sha256=sha(data),
        commit=b[side]["commit"],
        outcome=row["outcome"],
        proof=row["source_root_proof_hash"],
        closure=row["proof_closure_digest"],
        gate_hard=load(z / (side + "-gates.json.gz"))[a["path"]]["hard_reject"],
        related_s0=[
            dict(
                line=f["line"],
                file=f["file"],
                declaration=f["declaration"],
                attributed=name in f["roots"],
            )
            for f in s["findings"]
            if f["rule"] == "S0" and f["severity"] == "error" and f["file"] == b["path"]
        ],
    )
dd = compare(*ledgers)
save(z / "downstream-diff.json.gz", dd)
metrics = {
    k: any(r.get(k) for r in dd["changes"] if r["root"] == name)
    for k in ["type_changed", "root_proof_changed", "proof_closure_changed", "definitions_changed"]
}
save(
    z / "downstream.json",
    dict(
        case="F11", downstream_of=b["root"], root=name, path=a["path"], sides=sides, metrics=metrics
    ),
)
print(metrics, sides)
