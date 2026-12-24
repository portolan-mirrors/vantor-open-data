#!/usr/bin/env python3
"""Validate STAC objects and declared extensions with stac-node-validator.

Only STAC documents are passed to the validator, so style JSON is excluded.
Fails when the validator is absent or any document fails validation.

Run: python3 tests/test_stac_valid.py
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from publish import load_config  # noqa: E402

INSTALL = "npm install --global stac-node-validator@2.0.0"

# About 40,000 item files exceed one command line, so validate in batches.
BATCH = 2000


def batches(paths: list[str], size: int = BATCH) -> list[list[str]]:
    """Consecutive slices of at most `size` paths, covering every path once."""
    return [paths[start:start + size] for start in range(0, len(paths), size)]


def stac_paths(base: Path) -> list[str]:
    paths: list[str] = []
    for path in sorted(base.rglob("*.json")):
        rel = path.relative_to(base)
        if any(part.startswith(".") for part in rel.parts):
            continue
        if path.name.endswith(".style.json") or "styles" in rel.parts:
            continue
        try:
            doc = json.loads(path.read_text())
        except json.JSONDecodeError as exc:
            raise SystemExit(f"error  {rel}: invalid JSON ({exc})") from exc
        if isinstance(doc, dict) and doc.get("type") in {"Catalog", "Collection", "Feature"}:
            paths.append(str(path))
    return paths


def main() -> int:
    validator = shutil.which("stac-node-validator")
    if validator is None:
        raise SystemExit(f"stac-node-validator is not installed; run: {INSTALL}")
    config = load_config()
    paths = stac_paths(ROOT / config["publish_dir"])
    if not paths:
        raise SystemExit(f"no STAC objects found in {config['publish_dir']}/")
    groups = batches(paths)
    failed = 0
    for batch in groups:
        proc = subprocess.run([validator, *batch], capture_output=True, text=True)
        if proc.returncode != 0:
            failed += 1
            print(proc.stdout[-20000:])
            print(proc.stderr[-5000:])
    print(f"{len(paths)} STAC object(s) in {len(groups)} batch(es), {failed} failing")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
