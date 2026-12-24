#!/usr/bin/env python3
"""Run every SQL block in the published guides against the published data.

Each ```sql block in catalog/**/README.md and catalog/**/AGENTS.md reads a
published URL (an items.parquet on data.source.coop, or the registry). This
runs each one with DuckDB and fails when a block errors or returns no rows.
When a block is followed by a ```text block of stated output, the first
rows of the result must be the stated rows, every column, in order.

Only the hand-written root guides (catalog/README.md, catalog/AGENTS.md)
may hold free SQL. Every other guide is generated and carries upstream
text, so its SQL blocks must be the generator's point query, exactly, over
its own collection's index: anything else fails unrun. Each guide is also
compared with its published copy, so the check covers what readers see.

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
PUBLIC = "https://data.source.coop/portolan-mirrors/vantor-open-data"
TRUSTED = {CATALOG / "README.md", CATALOG / "AGENTS.md"}
NUM = r"-?\d{1,3}(?:\.\d{1,12})?"
TEMPLATE = (r"INSTALL spatial; LOAD spatial;\n"
            r"SELECT id, datetime, platform, assets\.visual\.href AS cog\n"
            r"FROM read_parquet\('URL'\)\n"
            rf"WHERE ST_Intersects\(geometry, ST_Point\({NUM}, {NUM}\)\)\n"
            r"ORDER BY datetime;\n")


def generated_ok(doc: Path, sql: str) -> bool:
    """A generated guide's SQL is the point query over its own index."""
    url = f"{PUBLIC}/{doc.parent.relative_to(CATALOG).as_posix()}/items.parquet"
    return re.fullmatch(TEMPLATE.replace("URL", re.escape(url)), sql) is not None


def cell(v) -> str:
    """A result value as the guides print it."""
    import datetime as dt
    if isinstance(v, dt.datetime):
        v = v.astimezone(dt.timezone.utc)
        return v.strftime("%Y-%m-%d %H:%M:%S.") + f"{v.microsecond // 1000:03d}Z"
    return str(v)


def published(doc: Path) -> bytes | None:
    import urllib.error
    import urllib.request
    url = f"{PUBLIC}/{doc.relative_to(CATALOG).as_posix()}"
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return r.read()
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise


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


def stated_rows(text: str) -> list[list[str]]:
    """The cells of each row of a stated output table, header skipped. The
    columns start where the header's names do, so a value may hold spaces."""
    lines = [line for line in text.strip("\n").splitlines() if line.strip()]
    starts = [m.start() for m in re.finditer(r"\S+", lines[0])]
    bounds = list(zip(starts, starts[1:] + [None]))
    return [[line[a:b].strip() for a, b in bounds] for line in lines[1:]]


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
        rel = doc.relative_to(ROOT)
        live = published(doc)
        if live != doc.read_bytes():
            failed += 1
            print(f"FAIL  {rel}: the published copy {'is missing' if live is None else 'differs'}")
        for sql, stated in blocks(doc):
            if args.max and ran >= args.max:
                break
            ran += 1
            if doc not in TRUSTED and not generated_ok(doc, sql):
                failed += 1
                print(f"FAIL  {rel}: not the generator's query; not run")
                continue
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
                want = stated_rows(stated)
                got = [[cell(v) for v in r] for r in rows[:len(want)]]
                if got != want:
                    failed += 1
                    bad = next(i for i, w in enumerate(want) if i >= len(got) or got[i] != w)
                    print(f"FAIL  {rel}: stated row {bad + 1} is not returned: {' '.join(want[bad])}")
                    continue
            print(f"ok    {rel}: {len(rows)} row(s)")
    print(f"\n{ran} SQL block(s), {failed} failing")
    return 1 if failed or not ran else 0


if __name__ == "__main__":
    sys.exit(main())
