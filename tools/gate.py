#!/usr/bin/env python3
"""Run tests/run_all.py on a copy of the repository that holds only some
collections.

The item JSON and items.parquet are gitignored and published, so a runner
has them only for the collections it rebuilt. tools/sync.py gates the
collections it rebuilt; CI gates every collection the rebuild produced and
reports the ones it could not (an event gone upstream keeps its published
build, but nothing on the runner can rebuild it). The other collections are
dropped from the copy, with the child links that point at them and any
subcatalog left empty.

    python3 tools/gate.py --built built.txt   # CI: the collections the build wrote
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog"

# Only these are copied into the gate tree, beside the pruned catalog.
GATE_FILES = ["tests", "tools", "docs", "catalog.publish.yaml", "requirements.txt"]

# The gates are offline and must not see the job's cloud credentials, which
# would change what the AWS session checks in tests/test_publish.py pick.
AWS_ENV = ("AWS_PROFILE", "AWS_DEFAULT_PROFILE", "AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY",
           "AWS_SESSION_TOKEN", "AWS_REGION", "AWS_DEFAULT_REGION", "AWS_ENDPOINT_URL")


def prune(catalog_dir: Path, excluded: set[str]) -> None:
    """Drop the child links to the excluded collections (paths relative to
    catalog_dir), deepest first, and the subcatalogs that leaves empty. Any
    other missing child stays, so the link gate reports it."""
    gone = {(catalog_dir / e).resolve() for e in excluded}
    cats = sorted(catalog_dir.glob("**/catalog.json"), key=lambda p: -len(p.parts))
    for path in cats:
        doc = json.loads(path.read_text())
        had = any(link["rel"] == "child" for link in doc["links"])
        doc["links"] = [
            link for link in doc["links"]
            if link["rel"] != "child" or (path.parent / link["href"]).resolve().parent not in gone
        ]
        if had and path.parent != catalog_dir and not any(link["rel"] == "child" for link in doc["links"]):
            gone.add(path.parent.resolve())
            shutil.rmtree(path.parent)
            continue
        path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")


def gate(keep: list[Path]) -> bool:
    keep_set = {p.resolve() for p in keep}
    with tempfile.TemporaryDirectory(prefix="vantor-gate-") as tmp:
        tree = Path(tmp)
        for name in GATE_FILES:
            src = ROOT / name
            if src.is_dir():
                shutil.copytree(src, tree / name, ignore=shutil.ignore_patterns("__pycache__"))
            elif src.exists():
                shutil.copy2(src, tree / name)
        excluded = {
            p.parent.relative_to(CATALOG).as_posix() for p in CATALOG.glob("**/collection.json")
            if p.parent.resolve() not in keep_set
        }
        shutil.copytree(CATALOG, tree / "catalog", ignore=lambda d, names: [
            n for n in names
            if (Path(d) / n).relative_to(CATALOG).as_posix() in excluded
        ])
        prune(tree / "catalog", excluded)
        print(f"gate: {len(keep)} collection(s) in {tree}", flush=True)
        env = {k: v for k, v in os.environ.items() if k not in AWS_ENV}
        return subprocess.run([sys.executable, str(tree / "tests" / "run_all.py")], env=env).returncode == 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--built", type=Path, required=True,
                        help="the collection directories the build wrote, one per line, "
                        "relative to catalog/ (tools/build_catalog.py --built-list)")
    args = parser.parse_args()
    dirs = sorted(p.parent for p in CATALOG.glob("**/collection.json"))
    built = {line.strip() for line in args.built.read_text().splitlines() if line.strip()}
    keep = [d for d in dirs if d.relative_to(CATALOG).as_posix() in built]
    for d in dirs:
        if d not in keep:
            print(f"warning {d.relative_to(CATALOG)}: not rebuilt here (gone upstream?); "
                  "its published build is not gated", flush=True)
            if os.environ.get("GITHUB_ACTIONS"):
                print(f"::warning::{d.relative_to(CATALOG)} was not rebuilt and is not gated")
    if not keep:
        print("error  no collection was rebuilt", file=sys.stderr)
        return 1
    return 0 if gate(keep) else 1


if __name__ == "__main__":
    sys.exit(main())
