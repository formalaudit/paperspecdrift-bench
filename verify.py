#!/usr/bin/env python3
"""Check the portable release. Never run the archived acquisition or project build scripts."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from review import quiz, track


def check_files(root):
    entries = (root / "SHA256SUMS").read_text().splitlines()
    expected = set()
    for line in entries:
        checksum, name = line.split("  ", 1)
        src = root / name
        assert src.resolve().is_relative_to(root) and not src.is_symlink()
        assert name not in expected and track.sha(src.read_bytes()) == checksum, name
        expected.add(name)
    assert {
        "README.md",
        "review/hf_space_blind_quiz.json",
        "tracks/track_b_verified/SHA256SUMS",
        "tracks/best_of_n_rlvr/SHA256SUMS",
    } <= expected
    print(f"PASS {len(entries)} release SHA-256 entries", flush=True)


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--case", help="repeat a single B2 comparison and print its answer and citations"
    )
    group.add_argument("--track-b", action="store_true", help="only verify Track B and the quiz")
    group.add_argument(
        "--build-quiz",
        action="store_true",
        help="regenerate the server-side quiz after checking Track B",
    )
    args = parser.parse_args()
    if not (args.case or args.track_b or args.build_quiz):
        check_files(track.ROOT)
    with track.archive() as ctx:
        quartets = {r["case"]: r for r in ctx.data if r["track"] == "B2"}
        if args.case:
            if args.case not in quartets:
                parser.error("choose " + ", ".join(sorted(quartets)))
            track.quartet(ctx, quartets[args.case])
        else:
            track.census(ctx)
            track.history(ctx)
            for r in quartets.values():
                track.quartet(ctx, r)
            print(
                "PASS 994 sealed entries, B2 40 historical Lean logs, 120 fresh scans and 120 fresh diffs"
            )
        asset = quiz.check_asset(ctx, args.build_quiz)
        if args.case:
            item = next(c for c in asset["cases"] if c["reveal"]["case"] == args.case)
            print(
                json.dumps(
                    dict(claims=item["prompt"]["sides"], **item["reveal"]),
                    indent=2,
                    ensure_ascii=False,
                )
            )
            return
    if args.track_b or args.build_quiz:
        return
    root = Path(__file__).resolve().parent
    for command in [
        ["split_c/verify_split_c.py", "--check-only"],
        ["tracks/best_of_n_rlvr/run_best_of_n.py", "--exhaustive"],
    ]:
        subprocess.run([sys.executable, "-B", *command], cwd=root, check=True)
    print("PASS portable checks. No external Git trees or new Lean compilations were used.")


if __name__ == "__main__":
    main()
