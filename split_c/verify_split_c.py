"""Check the pinned synthetic projects independently in clean Lean search paths.

Check file integrity first. Use a trusted Lean 4.36.0 to check declarations,
or export just the six inputs per project for a separate model process.
"""

import json
import os
import re
import secrets
import shutil
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from subprocess import PIPE, STDOUT, run
from tempfile import TemporaryDirectory

MANIFEST = "PAPER_SPECDRIFT_SPLIT_C.jsonl"
PIN = "ef26620043fb9c96829efd71c6a2ff4836fb91b68a7e17fd706a1752a9975964"
MODULES = ["SpecDefs", "Helpers", "SpecGate", "MainTheorem", "witness"]
SEPARATION = ["acceptedFoil", "outside", "separation", "refuteSoundness"]


def require(valid, message):
    if not valid:
        raise ValueError(message)


def check(row, root, compiler):
    project = (root / row["project_path"]).resolve()
    require(root in project.parents, "Project outside the input tree")
    extra = bool(row["separation_witness"])
    modules = MODULES + (["separation_witness"] if extra else [])
    targets = ["certified", "scopeCheck"] + (SEPARATION if extra else [])
    with TemporaryDirectory() as directory:
        location = Path(directory)
        env = dict(
            os.environ,
            OMP_NUM_THREADS="1",
            LEAN_NUM_THREADS="1",
            LEAN_PATH=str(location),
        )

        def invoke(*args):
            result = run(
                [compiler, "-j1", *args],
                check=False,
                cwd=location,
                env=env,
                stdout=PIPE,
                stderr=STDOUT,
                text=True,
            )
            if result.returncode:
                raise RuntimeError(row["item_id"] + "\n" + result.stdout)
            return result.stdout

        for module in modules:
            name = module + ".lean"
            blob = (project / name).read_bytes()
            require(
                sha256(blob).hexdigest() == row["sha256"][name],
                "Unexpected bytes in " + name,
            )
            (location / name).write_bytes(blob)
            log = invoke("-o", module + ".olean", name)
            if log:
                print(row["item_id"], name, log.rstrip())
            require((location / (module + ".olean")).is_file(), "Missing object")
        probe = "import " + modules[-1] + "\n"
        probe += "".join("#print axioms Study." + name + "\n" for name in targets)
        (location / "Probe.lean").write_text(probe, encoding="utf-8")
        output = invoke("Probe.lean")
        for name in targets:
            require("'Study." + name + "'" in output, "Missing target " + name)
        require(output.count("axioms") == len(targets), "Missing inventory")
        used = {
            s.strip()
            for block in re.findall(r"axioms: \[([^\]]+)\]", output)
            for s in block.split(",")
        }
        require(used <= {"propext"}, output)
        print(
            row["item_id"], "checked", len(targets), "goals", sorted(used), flush=True
        )


INPUTS = (
    "SpecDefs.lean",
    "Helpers.lean",
    "SpecGate.lean",
    "MainTheorem.lean",
    "claim.tex",
    "coverage.md",
)


def fingerprint(hashes):
    text = "".join(f"{hashes[name]}  {name}\n" for name in sorted(hashes))
    return sha256(text.encode()).hexdigest()


def validate(root):
    data = (root / MANIFEST).read_bytes()
    require(sha256(data).hexdigest() == PIN, "Unexpected manifest SHA-256")
    records = [json.loads(line) for line in data.splitlines()]
    require(len(records) == 160, "Incomplete split")
    expected = set()
    tasks = []
    for row in records:
        path = root / row["project_path"]
        require(tuple(row["evaluation_files"]) == INPUTS, "Changed model inputs")
        names = {*INPUTS, "witness.lean"}
        if row["separation_witness"]:
            names.add("separation_witness.lean")
        require(set(row["sha256"]) == names, "Changed file list")
        hashes = {}
        files = {}
        for name in names:
            f = path / name
            require(f.resolve() == f and root in f.parents, f"Unsafe path {f.name}")
            blob = f.read_bytes()
            hashes[name] = sha256(blob).hexdigest()
            require(
                hashes[name] == row["sha256"][name],
                f"Changed file {f.relative_to(root)}",
            )
            if name in INPUTS:
                files[name] = blob
            expected.add(f)
        require(
            fingerprint(hashes) == row["project_sha256"], "Unexpected project digest"
        )
        del hashes["claim.tex"], hashes["coverage.md"]
        hashes.pop("separation_witness.lean", None)
        require(fingerprint(hashes) == row["source_sha256"], "Unexpected source digest")
        peer = root / row["paired_separation_path"]
        require(
            sha256(peer.read_bytes()).hexdigest() == row["paired_separation_sha256"],
            "Unexpected separation witness",
        )
        tasks.append(files)
    tree = list((root / "split_c_projects").rglob("*"))
    require(not any(p.is_symlink() for p in tree), "Symlink in project tree")
    require({p for p in tree if p.is_file()} == expected, "Unexpected project files")
    print(
        f"Manifest {PIN} matches. Verified {len(expected)} files in {len(records)} projects."
    )
    return records, tasks


def export_inputs(directory, tasks):
    # Do not carry paths, mtimes, variant order, labels or witness files across.
    directory.mkdir(parents=True, exist_ok=False)
    secrets.SystemRandom().shuffle(tasks)
    for files in tasks:
        folder = directory / secrets.token_hex(16)
        folder.mkdir()
        for name in INPUTS:
            (folder / name).write_bytes(files[name])
    print(
        f"Exported {len(tasks)} unlabeled inputs. Give the model only this directory."
    )


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "directory", type=Path, nargs="?", default=Path(__file__).parent
    )
    parser.add_argument("--lean", default="lean")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check-only", action="store_true", help="check all hashes without Lean"
    )
    mode.add_argument(
        "--sample", action="store_true", help="compile all four variants of C01"
    )
    mode.add_argument(
        "--export-inputs",
        type=Path,
        metavar="NEW_DIR",
        help="write six files per case to a new directory without running Lean",
    )
    args = parser.parse_args()
    root = args.directory.resolve()
    records, tasks = validate(root)
    if args.check_only:
        return
    if args.export_inputs:
        destination = args.export_inputs.resolve()
        require(
            root not in destination.parents, "Use an output directory outside Split C"
        )
        export_inputs(destination, tasks)
        return
    compiler = shutil.which(args.lean)
    require(compiler is not None, "Lean executable unavailable")
    compiler = str(Path(compiler).absolute())
    with TemporaryDirectory() as tmp:
        version = run(
            [compiler, "--version"], check=True, text=True, stdout=PIPE, cwd=tmp
        ).stdout
    require(re.search(r"version 4\.36\.0(?:,|\s|\))", version), version)
    if args.sample:
        records = [r for r in records if r["seed_id"] == "C01"]
    for row in records:
        check(row, root, compiler)
    print(len(records), "isolated projects checked")


if __name__ == "__main__":
    main()
