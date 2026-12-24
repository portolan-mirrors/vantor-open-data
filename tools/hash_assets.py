#!/usr/bin/env python3
"""Hash the upstream objects whose ETag is no digest of their bytes.

S3 gives a single-part upload's MD5 as its ETag, and tools/build_catalog.py
turns that into file:checksum with no download. A multipart upload's ETag
(`<hex>-<parts>`) is not a digest, so those objects are streamed here,
straight into SHA-256, never written to disk, and the result is kept in
tools/asset_checksums/<program>.tsv:

    <key below events/>\t<ETag>\t<size>\t<sha256 hex>

A row is valid only while the object keeps that ETag: a replaced object
has a new ETag and is hashed again. Each read is bound to the listed ETag
(If-Match, and the response ETag is checked), so a digest is never filed
under another version of the object.

New rows go first to a gitignored cache beside the table,
`.new-<program>.tsv`, appended as each object finishes, so an interrupted
run resumes where it stopped and a sync that does not publish leaves the
tracked tables untouched. `promote()` merges the cache into the tables,
sorted, one row per key; tools/sync.py does that once its upload landed.

    python tools/hash_assets.py --snapshot ../work/upstream --hrefs hrefs.txt

hashes every object listed in hrefs.txt (one URL per line) whose ETag is
multipart and whose row is missing or stale, then promotes. tools/sync.py
calls `hash_missing()` for the new or replaced objects of the events it
rebuilds, and tools/build_catalog.py reads the rows through `checksums()`.

The objects are streamed and discarded: nothing is stored but the digest.
The repository's rule against downloading imagery is about copies; this
reads each object once, in the publisher's region where it can.
"""
from __future__ import annotations

import argparse
import hashlib
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parent.parent
TABLES = ROOT / "tools" / "asset_checksums"
BUCKETS = {
    "vantor": "https://vantor-opendata.s3.amazonaws.com/events/",
    "maxar": "https://maxar-opendata.s3.amazonaws.com/events/",
}
CHUNK = 8 << 20
WORKERS = 16
USER_AGENT = "portolan-mirror-hasher/1.0"


def program_of(url: str) -> str | None:
    return next((p for p, base in BUCKETS.items() if url.startswith(base)), None)


def key_of(url: str) -> str:
    """The object key below events/ of an already decoded URL."""
    return url[len(BUCKETS[program_of(url)]):]


def cache_path(program: str) -> Path:
    return TABLES / f".new-{program}.tsv"


Table = dict  # {key: {etag: (size, sha256 hex)}}


def _read_rows(path: Path, out: Table) -> None:
    if path.exists():
        for line in path.read_text().splitlines():
            cols = line.split("\t")
            if len(cols) == 4 and len(cols[3]) == 64:
                out.setdefault(cols[0], {})[cols[1]] = (int(cols[2]), cols[3])


def load_table(program: str) -> Table:
    """{key: {etag: (size, sha256 hex)}}: the tracked rows and the cached
    rows not promoted yet. Rows are per version, so a cached row for a
    replacement never hides the tracked row of the version listed now."""
    out: Table = {}
    _read_rows(TABLES / f"{program}.tsv", out)
    _read_rows(cache_path(program), out)
    return out


def has_row(table: Table, key: str, etag: str) -> bool:
    return etag in table.get(key, {})


def promote(versions: dict[str, str] | None = None) -> int:
    """Move cached rows into the tracked tables. With `versions` ({decoded
    URL: ETag}, what published metadata uses), only those versions move,
    each replacing its key's tracked rows; the rest stay cached. Without,
    every cached row is added beside the tracked rows of its key, so no
    version the listing may still use loses its row. Returns the rows moved."""
    moved = 0
    for program in BUCKETS:
        cache = cache_path(program)
        if not cache.exists():
            continue
        cached: list[tuple[str, str, int, str]] = []
        for line in cache.read_text().splitlines():
            cols = line.split("\t")
            if len(cols) == 4 and len(cols[3]) == 64:
                cached.append((cols[0], cols[1], int(cols[2]), cols[3]))
        want = None if versions is None else {
            key_of(u): e for u, e in versions.items() if program_of(u) == program}
        tracked: Table = {}
        _read_rows(TABLES / f"{program}.tsv", tracked)
        replaced: set[str] = set()
        keep = []
        for key, etag, size, sha in cached:
            if want is None:
                tracked.setdefault(key, {})[etag] = (size, sha)
                moved += 1
            elif want.get(key) == etag:
                if key not in replaced:
                    tracked[key] = {}
                    replaced.add(key)
                tracked[key][etag] = (size, sha)
                moved += 1
            else:
                keep.append(f"{key}\t{etag}\t{size}\t{sha}\n")
        if len(keep) < len(cached):
            write_table(program, tracked)
        if keep:
            # Atomically: an interruption must not lose the cached rows.
            tmp = cache.with_suffix(".tsv.tmp")
            tmp.write_text("".join(keep))
            tmp.replace(cache)
        else:
            cache.unlink()
    return moved


def write_table(program: str, table: Table) -> None:
    TABLES.mkdir(parents=True, exist_ok=True)
    path = TABLES / f"{program}.tsv"
    tmp = path.with_suffix(".tsv.tmp")
    tmp.write_text("".join(f"{k}\t{e}\t{s}\t{h}\n" for k, rows in sorted(table.items())
                           for e, (s, h) in sorted(rows.items())))
    tmp.replace(path)


def checksums(program: str, listing: dict[str, tuple[int, str]], table: Table | None = None) -> dict[str, str]:
    """{url: sha256 multihash} for the listed version of each object."""
    base = BUCKETS[program]
    out = {}
    for key, rows in (load_table(program) if table is None else table).items():
        url = base + key
        etag = listing.get(url, (None, None))[1]
        if etag in rows:
            out[url] = "1220" + rows[etag][1]
    return out


class ObjectChanged(RuntimeError):
    """The object no longer has the listed ETag: it was replaced."""


def _norm(etag: str | None) -> str:
    return (etag or "").strip().strip('"').lower()


def stream_sha256(url: str, size: int, etag: str | None = None, sleep=time.sleep) -> str:
    """The SHA-256 of one object, streamed; retried from scratch on error.
    With `etag`, the read is bound to that version of the object."""
    quoted = quote(url, safe=":/")
    headers = {"User-Agent": USER_AGENT}
    if etag and url.startswith("http"):
        headers["If-Match"] = f'"{_norm(etag)}"'
    last: Exception | None = None
    for attempt in range(5):
        try:
            h = hashlib.sha256()
            n = 0
            req = urllib.request.Request(quoted, headers=headers)
            with urllib.request.urlopen(req, timeout=120) as resp:
                got = resp.headers.get("ETag") if url.startswith("http") else None
                if etag and got is not None and _norm(got) != _norm(etag):
                    raise ObjectChanged(f"{url}: ETag {_norm(got)}, listed {_norm(etag)}")
                while True:
                    block = resp.read(CHUNK)
                    if not block:
                        break
                    h.update(block)
                    n += len(block)
            if n != size:
                raise OSError(f"read {n} bytes, listing says {size}")
            return h.hexdigest()
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                raise
            if exc.code == 412:
                raise ObjectChanged(f"{url}: no longer ETag {_norm(etag)}") from None
            last = exc
        except OSError as exc:
            last = exc
        sleep(2 ** attempt)
    raise RuntimeError(f"{url}: {last}")


def hash_missing(wanted: list[tuple[str, int, str]], workers: int = WORKERS,
                 progress: Path | None = None, tables: dict[str, dict] | None = None) -> int:
    """Hash every (url, size, etag) whose row is missing or stale, appending
    each new row to the cache as it finishes, so a killed run loses at most
    the objects in flight. `tables` ({program: load_table(program)}) is
    updated in place when given. Returns how many objects failed."""
    by_program: dict[str, dict] = tables if tables is not None else {p: load_table(p) for p in BUCKETS}
    todo = [(u, s, e) for u, s, e in wanted
            if program_of(u) and not has_row(by_program[program_of(u)], key_of(u), e)]
    total = sum(s for _, s, _ in todo)
    if not todo:
        return 0
    TABLES.mkdir(parents=True, exist_ok=True)
    files = {p: open(cache_path(p), "a") for p in BUCKETS}
    lock = threading.Lock()
    done_bytes = 0
    done = 0
    failed = 0
    start = time.time()

    def report() -> None:
        rate = done_bytes / max(1e-9, time.time() - start)
        eta = (total - done_bytes) / rate / 3600 if rate else float("inf")
        line = (f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} {done}/{len(todo)} objects, "
                f"{done_bytes / 1e12:.3f}/{total / 1e12:.3f} TB, {rate / 1e6:.0f} MB/s, "
                f"ETA {eta:.1f} h, {failed} failed")
        print(line, flush=True)
        if progress:
            progress.write_text(line + "\n")

    with ThreadPoolExecutor(workers) as pool:
        futures = {pool.submit(stream_sha256, u, s, e): (u, s, e) for u, s, e in todo}
        last = time.time()
        for f in as_completed(futures):
            u, s, e = futures[f]
            try:
                sha = f.result()
            except Exception as exc:  # noqa: BLE001 - counted, retried next run
                failed += 1
                print(f"error  {exc}".splitlines()[0], file=sys.stderr, flush=True)
                continue
            p = program_of(u)
            with lock:
                files[p].write(f"{key_of(u)}\t{e}\t{s}\t{sha}\n")
                files[p].flush()
                by_program[p].setdefault(key_of(u), {})[e] = (s, sha)
                done += 1
                done_bytes += s
            if time.time() - last > 60:
                report()
                last = time.time()
    for fh in files.values():
        fh.close()
    for p in BUCKETS:
        if cache_path(p).exists() and not cache_path(p).stat().st_size:
            cache_path(p).unlink()
    report()
    return failed


def listing_of(snapshot: Path, required: set[str] = frozenset()) -> dict[str, tuple[int, str]]:
    """{url: (size, etag)} for every object in the snapshot's listings.
    Raises when the listing of a program in `required` is missing."""
    out = {}
    for program in BUCKETS:
        path = snapshot / program / "sizes.tsv"
        if not path.exists():
            if program in required:
                raise SystemExit(f"no bucket listing at {path}: crawl the snapshot first")
            continue
        for line in path.read_text().splitlines():
            cols = line.split("\t")
            out[unquote(cols[0])] = (int(cols[1]), cols[2].strip().strip('"').lower())
    return out


def needs_hash(etag: str) -> bool:
    """A multipart ETag: no digest of the bytes."""
    return "-" in etag


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--snapshot", type=Path)
    parser.add_argument("--hrefs", type=Path, help="one asset URL per line")
    parser.add_argument("--progress", type=Path, help="file that holds the latest progress line")
    parser.add_argument("--workers", type=int, default=WORKERS)
    parser.add_argument("--promote", action="store_true",
                        help="only merge the cache of new rows into the tracked tables")
    args = parser.parse_args()
    if args.promote:
        print(f"promoted {promote()} row(s)")
        return 0
    if not (args.snapshot and args.hrefs):
        parser.error("--snapshot and --hrefs are needed to hash")
    urls = sorted(set(args.hrefs.read_text().split()))
    listing = listing_of(args.snapshot, {p for p in map(program_of, map(unquote, urls)) if p})
    wanted = []
    for url in urls:
        url = unquote(url)
        if url in listing and needs_hash(listing[url][1]) and listing[url][0] > 0:
            wanted.append((url, listing[url][0], listing[url][1]))
    print(f"{len(wanted):,} multipart objects, {sum(s for _, s, _ in wanted) / 1e12:.2f} TB", flush=True)
    failed = hash_missing(wanted, args.workers, args.progress)
    if failed:
        print(f"{failed} object(s) failed; nothing promoted. Run again to finish, it resumes", file=sys.stderr)
        return 1
    print(f"promoted {promote({u: e for u, _, e in wanted})} row(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
