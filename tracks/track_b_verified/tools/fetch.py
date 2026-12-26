"""Public HTTPS read only. A pinned shallow clone, no submodules or LFS."""

import concurrent.futures as cf
import json
import os
import subprocess as sp
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = ROOT / "track_b_verified"


def git(d, *args):
    return sp.check_output(
        [
            "git",
            "-c",
            "core.hooksPath=/dev/null",
            "-c",
            "credential.helper=",
            "-c",
            "protocol.file.allow=never",
            "-C",
            str(d),
            *args,
        ],
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_LFS_SKIP_SMUDGE": "1"},
        text=True,
    ).strip()


def clone(r):
    d = ROOT / "clones" / r["id"]
    d.mkdir(exist_ok=True, parents=True)
    assert r["license"] == "Apache-2.0" and r["repo_url"] == "https://github.com/" + r["repo"]
    if not (d / ".git").exists():
        git(d, "init", "-q")
        git(d, "remote", "add", "origin", r["repo_url"] + ".git")
        git(d, "remote", "set-url", "--push", "origin", "disabled://read-only")
    assert git(d, "remote", "get-url", "origin") == r["repo_url"] + ".git"
    if not (d / "LICENSE").exists():
        git(
            d,
            "fetch",
            "-q",
            "--depth=" + str(r.get("depth", 75)),
            "--no-tags",
            "--no-recurse-submodules",
            "origin",
            r["commit"],
        )
        assert "Apache License" in git(
            d, "show", r["commit"] + ":LICENSE"
        ) and "Version 2.0" in git(d, "show", r["commit"] + ":LICENSE")
        git(d, "checkout", "-q", "--detach", r["commit"])
    assert git(d, "rev-parse", "HEAD") == r["commit"] and git(d, "status", "--porcelain") == ""
    print(
        r["id"],
        r["repo"],
        git(d, "rev-list", "--count", "HEAD"),
        git(d, "log", "-1", "--format=%H %s")[:130],
        flush=True,
    )


if __name__ == "__main__":
    ids = sys.argv[1:]
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        jobs = {
            pool.submit(clone, r): r["id"]
            for r in json.loads((T / "provenance/pins.json").read_text())
            if not ids or r["id"] in ids
        }
        errors = []
        for j in cf.as_completed(jobs):
            if j.exception():
                print(jobs[j], j.exception(), flush=True)
                errors.append(jobs[j])
    if errors:
        raise SystemExit(str(errors))
