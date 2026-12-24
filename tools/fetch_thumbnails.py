#!/usr/bin/env python3
"""Download the published thumbnail of every tracked collection.

Thumbnails are gitignored. CI rebuilds the catalog from upstream, and
tools/build_catalog.py only declares a thumbnail asset when the file exists,
so CI fetches the published copies first. The build then writes the same
size and checksum that the tracked collection.json holds.

A collection whose thumbnail is not published yet (a new event) is reported
and skipped; tools/thumbnails.py renders the missing ones after this. It
exits 1 only when no tracked collection declares a thumbnail at all, which
means the tracked tree is missing, not that a thumbnail is.

Usage: python3 tools/fetch_thumbnails.py
"""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from publish import load_config  # noqa: E402


def main() -> int:
    config = load_config()
    base = ROOT / config["publish_dir"]
    public = config["public_base"].rstrip("/")
    missing = 0
    fetched = 0
    declared = 0
    for path in sorted(base.glob("**/collection.json")):
        coll = json.loads(path.read_text())
        asset = coll.get("assets", {}).get("thumbnail")
        if not asset:
            continue
        declared += 1
        rel = (path.parent / asset["href"]).resolve().relative_to(base.resolve()).as_posix()
        try:
            with urllib.request.urlopen(f"{public}/{rel}", timeout=60) as resp:
                (base / rel).write_bytes(resp.read())
            fetched += 1
        except urllib.error.HTTPError as exc:
            if exc.code != 404:
                raise
            print(f"missing {rel}: not published yet; tools/thumbnails.py renders it")
            missing += 1
    print(f"fetched {fetched} thumbnail(s), {missing} not published")
    if not declared:
        print("error  no tracked collection declares a thumbnail", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
