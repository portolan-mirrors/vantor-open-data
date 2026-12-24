#!/usr/bin/env python3
"""Run every SQL block in the published guides against the published data.

Each ```sql block in catalog/**/README.md and catalog/**/AGENTS.md reads a
published URL (an items.parquet on data.source.coop, or the registry). This
runs each one with DuckDB and fails when a block errors or returns no rows.
When a block is followed by a ```text block of stated output, the first
column of every stated row must appear in the result, so a stated result
that the data no longer gives fails too.

It needs the network and duckdb, so it runs on a schedule
(.github/workflows/docs.yml), not on every pull request.

Run: python3 tests/test_doc_queries.py [--max N]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog"
FENCE = re.compile(r"```(\w+)\n(.*?)```", re.S)


def blocks(path: Path) -> list[tuple[str, str | None]]:
    """(sql, stated output or None) for each SQL block of a document."""
    found = FENCE.findall(path.read_text())
    out = []
    for i, (lang, body) in enumerate(found):
        if lang != "sql":
            continue
        stated = found[i + 1][1] if i + 1 < len(found) and found[i + 1][0] == "text" else None
        out.append((body, stated))
    return out


def stated_keys(text: str) -> list[str]:
    """First column of each row of a stated output table, header skipped."""
    rows = [line.split()[0] for line in text.strip().splitlines() if line.strip()]
    return rows[1:]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--max", type=int, default=0, help="run at most this many blocks (0: all)")
    args = parser.parse_args()
    try:
        import duckdb
    except ImportError:
        raise SystemExit("duckdb is required: pip install duckdb")

    docs = sorted(p for name in ("README.md", "AGENTS.md") for p in CATALOG.glob(f"**/{name}"))
    con = duckdb.connect()
    con.execute("INSTALL spatial; LOAD spatial; INSTALL httpfs; LOAD httpfs;")
    ran = failed = 0
    for doc in docs:
        for sql, stated in blocks(doc):
            if args.max and ran >= args.max:
                break
            ran += 1
            rel = doc.relative_to(ROOT)
            body = re.sub(r"^\s*(INSTALL|LOAD) \w+;\s*", "", sql, flags=re.M | re.I)
            try:
                rows = con.execute(body).fetchall()
            except Exception as exc:  # noqa: BLE001 - report every failing block
                failed += 1
                print(f"FAIL  {rel}: {exc}".splitlines()[0])
                continue
            if not rows:
                failed += 1
                print(f"FAIL  {rel}: the query returned no rows")
                continue
            if stated:
                got = {str(r[0]) for r in rows}
                missing = [k for k in stated_keys(stated) if k not in got]
                if missing:
                    failed += 1
                    print(f"FAIL  {rel}: stated rows not returned: {', '.join(missing)}")
                    continue
            print(f"ok    {rel}: {len(rows)} row(s)")
    print(f"\n{ran} SQL block(s), {failed} failing")
    return 1 if failed or not ran else 0


if __name__ == "__main__":
    sys.exit(main())
