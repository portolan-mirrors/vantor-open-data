#!/usr/bin/env python3
"""Bring the catalog level with upstream: rebuild only the events that changed.

Run daily by .github/workflows/sync.yml, with no agent or person involved.

1. **Detect.** List both upstream buckets under events/ (about 270 anonymous
   ListObjectsV2 calls for 270,000 objects) and hash each event's STAC JSON
   keys and ETags. Compare with tools/upstream_state.json, the hashes of the
   last published sync. Equal hashes mean nothing changed: exit, publish
   nothing. No item JSON is fetched to find that out.
2. **Add** an upstream event that tools/events.yaml lacks, with an entry
   derived from its id (marked `added_by: tools/sync.py`). Both programs
   publish disaster imagery under the same licence, so a new event is new
   imagery of this catalog, not a new dataset to review. A removed event
   stays at its last build, and the run reports it.
3. **Crawl and build** the changed and new events only. The subcatalogs and
   the root are regenerated from every collection.json on disk.
4. **Archive** the outgoing items.parquet of each changed event: download it
   from the bucket, check it against the `file:checksum` in collection.json,
   and stage it as versions/items-<date>.parquet, where <date> is the UTC date
   it was extracted. tools/build_catalog.py records it as a `version-<date>`
   asset. Objects under versions/ are never overwritten.
5. **Thumbnail** a new event (tools/thumbnails.py), then rebuild it so the
   collection records the thumbnail's size and checksum.
6. **Gate** a copy of the repository that holds only the rebuilt collections,
   with tests/run_all.py.
7. **Publish** with tools/publish.py (archives first, metadata last), then
   write the new state. A failed event rolls back to its last build; the
   others still publish and the run exits 1.

The workflow commits the changed tracked files from a separate job.

    python3 tools/sync.py --check                  # detect only, print the plan
    python3 tools/sync.py --dry-run                # detect, rebuild, gate; no upload
    python3 tools/sync.py --publish                # the scheduled run
    python3 tools/sync.py --publish --config catalog.publish.gateway.yaml
    python3 tools/sync.py --publish --events A,B --force   # rebuild these anyway

Needs the build dependencies (requirements.txt), and boto3 for --publish.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_catalog as build  # noqa: E402
import gate as gates  # noqa: E402
import crawl_upstream as crawl  # noqa: E402
import bucket_lock  # noqa: E402
import hash_assets  # noqa: E402
from publish import load_config  # noqa: E402

STATE = ROOT / "tools" / "upstream_state.json"
EVENTS = ROOT / "tools" / "events.yaml"
CATALOG = ROOT / "catalog"

HAZARDS = [
    ("earthquake", "earthquake"), ("quake", "earthquake"),
    ("flood", "flood"), ("monsoon", "flood"), ("rain", "flood"),
    ("cyclone", "tropical cyclone"), ("hurricane", "tropical cyclone"),
    ("typhoon", "tropical cyclone"), ("storm", "tropical cyclone"),
    ("fire", "wildfire"), ("volcan", "volcanic eruption"), ("eruption", "volcanic eruption"),
    ("landslide", "landslide"), ("mudslide", "landslide"),
    ("explosion", "explosion"), ("ebola", "epidemic"), ("tornado", "tornado"),
    ("tsunami", "tsunami"), ("drought", "drought"),
]


def log(msg: str) -> None:
    print(msg, flush=True)


# --- detect -----------------------------------------------------------------

def upstream_digests(snapshot: Path, relist: bool = True) -> dict[str, dict[str, dict]]:
    """{program: {event: {"digest", "source_updated"}}} from a fresh listing.

    Only events the upstream root catalog links are reported. The digest
    covers the key and ETag of every object under the event's prefix, so a
    new, changed or deleted item, collection or asset file changes it: the
    build reads asset sizes, checksums and presence from the listing, and
    the overview mosaic reads the COGs. `source_updated` stays the newest
    LastModified of the STAC JSON only. With
    relist=False the root catalogs and listings already in the snapshot are
    used, so the digests describe exactly what was built from it.
    """
    out: dict[str, dict[str, dict]] = {}
    for program, root_url in crawl.ROOTS.items():
        pdir = snapshot / program
        pdir.mkdir(parents=True, exist_ok=True)
        if relist:
            root = crawl.fetch_json(root_url)
            (pdir / "catalog.json").write_text(json.dumps(root, indent=1))
            n = crawl.list_sizes(root_url, pdir / "sizes.tsv")
            log(f"listed {program}: {n:,} objects")
        else:
            root = json.loads((pdir / "catalog.json").read_text())
        lines: dict[str, list[str]] = {}
        modified: dict[str, str] = {}
        for line in (pdir / "sizes.tsv").read_text().splitlines():
            url, _size, etag, stamp = line.split("\t")
            if "/events/" not in url:
                continue
            rel = unquote(url).split("/events/", 1)[1]
            event = rel.split("/", 1)[0]
            lines.setdefault(event, []).append(f"{rel}\t{etag}")
            if url.endswith(".json"):
                modified[event] = max(modified.get(event, ""), stamp.replace(".000Z", "Z"))
        linked = [crawl.event_id_of(u) for u in crawl.links(root, root_url, "child")]
        out[program] = {}
        for event in linked:
            body = "\n".join(sorted(lines.get(event, [])))
            out[program][event] = {
                "digest": hashlib.sha256(body.encode()).hexdigest(),
                "source_updated": modified.get(event),
            }
    return out


def load_state() -> dict:
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {"programs": {}}


def pending_events(pending: dict, events: list[dict]) -> set[str]:
    """The known events a failed sync left pending: rebuilt this run."""
    return set(pending.get("events", {})) & {ev["upstream_id"] for ev in events}


def foreign_index(live: str | None, tracked: str | None, rebuilt: str | None, pending: list[str]) -> bool:
    """Whether the live index is another writer's: neither the tracked one,
    nor this run's, nor one that failed runs of this sync uploaded."""
    return live not in {tracked, rebuilt, *pending}


def plan(current: dict, state: dict, events: list[dict], force: set[str]) -> dict:
    known = {ev["upstream_id"] for ev in events}
    changed, new, removed = [], [], []
    for program, evs in current.items():
        before = state.get("programs", {}).get(program, {})
        for event, info in evs.items():
            if event not in known:
                new.append((program, event))
            elif event in force or before.get(event, {}).get("digest") != info["digest"]:
                changed.append(event)
        for event in before:
            if event not in evs:
                removed.append((program, event))
    return {"changed": sorted(changed), "new": sorted(new), "removed": sorted(removed)}


# --- add new events ---------------------------------------------------------

def guess_year(event: str, event_date: str | None, latest_datetime: str | None) -> int:
    """The year of the event, for its subcatalog.

    A four-digit year in the name wins, then the publisher's event date, then
    the year of the newest scene (post-event imagery is the newest; pre-event
    scenes can be years older). A two-digit suffix is too ambiguous to trust
    while a scene date exists: "Cyclone-Chido-Dec15" is 2024, the 15th.
    """
    m = re.search(r"(?<!\d)(20\d\d)(?!\d)", event)
    if m:
        return int(m.group(1))
    if event_date:
        return int(event_date[:4])
    if latest_datetime:
        return int(latest_datetime[:4])
    m = re.search(r"(?<!\d)([12]\d)(?!\d)", event)
    if m:
        return 2000 + int(m.group(1))
    return datetime.now(timezone.utc).year


def new_event_entry(program: str, event: str, snapshot: Path) -> dict:
    src = snapshot / program / event
    upstream = json.loads((src / "collection.json").read_text())
    latest = None
    with (src / "items.jsonl").open() as fh:
        for line in fh:
            if line.strip():
                dt = build.rfc3339(json.loads(line)["item"]["properties"]["datetime"])
                latest = max(latest or dt, dt)
    title = (upstream.get("title") or "").strip()
    if not title or title == event:
        title = event.replace("-", " ").replace("_", " ")
    lowered = event.lower()
    hazard = next((h for k, h in HAZARDS if k in lowered), "disaster")
    return {
        "upstream_id": event,
        "program": program,
        "slug": build.safe_component(lowered.replace("_", "-"), "collection id"),
        "title": title,
        "year": guess_year(event, upstream.get("odp:event_date"), latest),
        "hazard": hazard,
        "added_by": "tools/sync.py",
    }


def slug_clash(entry: dict, existing: list[dict]) -> str | None:
    """Why a new event cannot take its collection id, or None."""
    for e in existing:
        if e["slug"] == entry["slug"]:
            return (f"its collection id {entry['slug']} is already {e['upstream_id']}'s; "
                    "add it to tools/events.yaml by hand with a distinct slug")
    return None


def append_events(entries: list[dict]) -> None:
    """Append to tools/events.yaml as text, so its comments survive."""
    text = EVENTS.read_text().rstrip("\n") + "\n"
    for e in entries:
        text += (
            f"  - upstream_id: {e['upstream_id']}\n"
            f"    program: {e['program']}\n"
            f"    slug: {e['slug']}\n"
            f"    title: {json.dumps(e['title'])}\n"
            f"    year: {e['year']}\n"
            f"    hazard: {e['hazard']}\n"
            f"    added_by: {e['added_by']}\n"
        )
    EVENTS.write_text(text)


# --- archive ----------------------------------------------------------------

def fetch(url: str) -> bytes | None:
    try:
        return crawl.fetch_bytes(url)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise


def exists(url: str) -> bool:
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": crawl.USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=60):
            return True
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 404):
            return False
        raise


def public_url(config: dict, path: Path) -> str:
    rel = path.relative_to(ROOT / config["publish_dir"]).as_posix()
    return f"{config['public_base'].rstrip('/')}/{rel}"


class ArchiveConflict(RuntimeError):
    """The bucket holds bytes this run did not expect. Another writer is
    involved, so the whole run stops: no event of it publishes."""


def digest(data: bytes) -> str:
    return "1220" + hashlib.sha256(data).hexdigest()


def outgoing(coll_dir: Path, config: dict, coll: dict) -> tuple[Path, bytes, bool, str | None] | None:
    """The published index this rebuild may replace, verified.

    Returns (archive path, the index bytes, already archived, the live
    index's checksum). `coll` is the
    collection.json as published. The bytes are the published items.parquet,
    checked against its recorded checksum; or, when a run uploaded the
    archive and failed before committing, the archive itself, which must
    hold the same bytes. Anything else raises ArchiveConflict. None when
    there is no index (a single-scene event).
    """
    asset = coll.get("assets", {}).get("items")
    if not asset:
        return None
    label = coll["updated"][:10]
    taken = {k[len("version-"):] for k in coll["assets"] if k.startswith("version-")}
    n = 1
    while (label if n == 1 else f"{label}-{n}") in taken:
        n += 1
    label = label if n == 1 else f"{label}-{n}"
    out = coll_dir / "versions" / f"items-{label}.parquet"
    want = asset["file:checksum"]
    live = fetch(public_url(config, coll_dir / "items.parquet"))
    live_digest = digest(live) if live is not None else None
    if exists(public_url(config, out)):
        data = fetch(public_url(config, out)) or b""
        if digest(data) != want:
            raise ArchiveConflict(f"{coll_dir.name}: {out.name} is already published with other bytes; "
                                  "archives are never overwritten. Find the writer first.")
        # The caller checks that the live index is the tracked one or this
        # run's: a third version between them would be lost.
        return out, data, True, live_digest
    data = live
    if data is None:
        raise ArchiveConflict(f"{coll_dir.name}: the published items.parquet is missing")
    if digest(data) != want:
        raise ArchiveConflict(
            f"{coll_dir.name}: the published items.parquet does not match collection.json "
            f"({digest(data)} != {want}). Another process wrote to the bucket; find it first."
        )
    return out, data, False, live_digest


def stage(out: Path, data: bytes) -> Path:
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(data)
    return out


# --- per-event rebuild with rollback ----------------------------------------

def backup(coll_dir: Path, into: Path) -> Path | None:
    if not coll_dir.exists():
        return None
    dest = into / coll_dir.relative_to(CATALOG)
    shutil.copytree(coll_dir, dest)
    return dest


def restore(coll_dir: Path, saved: Path | None) -> None:
    if coll_dir.exists():
        shutil.rmtree(coll_dir)
    if saved is not None:
        shutil.copytree(saved, coll_dir)


def restore_thumbnail(coll_dir: Path, config: dict, coll: dict) -> None:
    """Fetch the published thumbnail a collection declares and check its
    bytes against the declared checksum. Raises when it cannot."""
    asset = coll.get("assets", {}).get("thumbnail")
    if not asset:
        return
    path = coll_dir / "thumbnail.jpg"
    if path.exists() and digest(path.read_bytes()) == asset.get("file:checksum"):
        return
    data = fetch(public_url(config, path))
    if data is None or digest(data) != asset.get("file:checksum"):
        raise RuntimeError("its published thumbnail could not be fetched or does not match its "
                           "checksum; retrying next run")
    path.write_bytes(data)


def render_thumbnails(slugs: list[str]) -> None:
    if not slugs:
        return
    subprocess.run(
        [sys.executable, str(ROOT / "tools" / "thumbnails.py"), "--only", ",".join(slugs)],
        check=False,
    )


def render_overview(coll_dir: Path) -> bool:
    """(Re)build the event's overview mosaic from its items' COG overviews.
    True when there is one; a one-scene event has none."""
    overview = coll_dir / "overview.tif"
    overview.unlink(missing_ok=True)  # an old mosaic would miss the new scenes
    subprocess.run(
        [sys.executable, str(ROOT / "tools" / "overviews.py"), "--only", coll_dir.name],
        check=False,
    )
    return overview.exists()


# --- publish ----------------------------------------------------------------

def bucket_client(config: dict):
    """(boto3 S3 client, bucket, prefix) for the publish target."""
    from publish import aws_session, s3_client, split_s3_uri
    bucket, prefix = split_s3_uri(config["write_prefix"])
    return s3_client(aws_session(config), config), bucket, prefix


def asset_hrefs(coll_dir: Path) -> list[str]:
    """Every absolute asset href of a built collection and its items."""
    coll = json.loads((coll_dir / "collection.json").read_text())
    docs = [coll] + list(build_items(coll_dir, coll))
    return sorted({a["href"] for d in docs for a in (d.get("assets") or {}).values()
                   if a.get("href", "").startswith("http")})


def build_items(coll_dir: Path, coll: dict):
    from thumbnails import walk_items
    return walk_items(coll_dir / "collection.json", coll)


def multipart_versions(coll_dir: Path, listing: dict) -> list[tuple[str, int, str]]:
    """(decoded URL, size, ETag) of the event's objects uploaded in parts."""
    out = []
    for href in asset_hrefs(coll_dir):
        url = unquote(href)
        size, etag = listing.get(url, (0, ""))
        if size and hash_assets.needs_hash(etag) and hash_assets.program_of(url):
            out.append((url, size, etag))
    return out


def hash_new_assets(coll_dir: Path, listing: dict, tables: dict) -> dict[str, str]:
    """Hash the event's multipart objects whose listed version has no row
    in tools/asset_checksums (new or replaced since). `listing` and
    `tables` are loaded once per run; `tables` is updated in place.

    Returns {url: multihash} for every multipart object of the event that
    has a row, hashed now or earlier in the run (a shared object an earlier
    event hashed before failing still reaches this event's build)."""
    versions = multipart_versions(coll_dir, listing)
    todo = [w for w in versions
            if not hash_assets.has_row(tables[hash_assets.program_of(w[0])], hash_assets.key_of(w[0]), w[2])]
    if todo:
        log(f"hashing {len(todo)} new or replaced object(s), {sum(t[1] for t in todo) / 1e9:.1f} GB")
        if hash_assets.hash_missing(todo, tables=tables):
            raise RuntimeError("some of its objects could not be hashed; retrying next run")
    out = {}
    for u, _, e in versions:
        row = tables[hash_assets.program_of(u)].get(hash_assets.key_of(u), {}).get(e)
        if row:
            out[u] = "1220" + row[1]
    return out


def promote_published(rebuilt: list[Path], listing: dict | None) -> None:
    """Move into the tracked tables the cached rows of exactly the object
    versions the published (or kept) metadata uses."""
    if listing is None:
        return
    versions = {u: e for d in rebuilt for u, _, e in multipart_versions(d, listing)}
    if versions:
        hash_assets.promote(versions)


def bucket_ahead(config: dict) -> str | None:
    """The published root's `updated`, when it is newer than the tracked one:
    a run published and its commit never landed."""
    data = fetch(public_url(config, CATALOG / "catalog.json"))
    if data is None:
        return None
    remote = json.loads(data).get("updated", "")
    local = json.loads((CATALOG / "catalog.json").read_text()).get("updated", "")
    return remote if remote > local else None


def group_files() -> list[Path]:
    """The catalog, README and AGENTS of the root and every subcatalog above
    the collections. A collection's browsing catalogs (under groups/) belong
    to that collection: they go out only when it was rebuilt, with the rest
    of its directory, never from an old local build."""
    out = []
    for cat in CATALOG.glob("**/catalog.json"):
        rel = cat.relative_to(CATALOG).parent.parts
        if any((CATALOG.joinpath(*rel[:i]) / "collection.json").exists() for i in range(1, len(rel) + 1)):
            continue
        for name in ("catalog.json", "README.md", "AGENTS.md"):
            if (cat.parent / name).exists():
                out.append(cat.parent / name)
    return sorted(out)


def published_root(config: dict) -> bytes | None:
    """The published root catalog's bytes; None when it is absent. Raises
    when the bucket cannot be read."""
    return fetch(public_url(config, CATALOG / "catalog.json"))


def publish_list(rebuilt: list[Path], new_archives: list[Path]) -> list[str]:
    """What a sync uploads: the files of the rebuilt collections, the
    archives this run staged, and the root and subcatalog documents.
    Nothing of a collection this run did not rebuild and gate, and no
    archive it did not stage: a published archive is never sent again."""
    from publish import is_publishable
    paths = {a.relative_to(CATALOG) for a in new_archives}
    for d in rebuilt:
        for f in d.rglob("*"):
            if f.is_file() and "versions" not in f.relative_to(d).parts:
                paths.add(f.relative_to(CATALOG))
    paths.update(f.relative_to(CATALOG) for f in group_files())
    # Hand-made files the root links, such as its icon, go out before the
    # root. They are not generated, so a rollback never touches them.
    paths.update(f.relative_to(CATALOG) for f in (CATALOG / "_assets").glob("*") if f.is_file())
    return sorted(p.as_posix() for p in paths if is_publishable(p))


def publish(config_path: Path, listing: Path, lock_file: Path) -> int:
    """tools/publish.py's exit code: 0 uploaded, 3 an upload failed (some
    objects may have landed), anything else stopped before any upload. It
    renews the lock this run holds, recorded in lock_file, between phases."""
    return subprocess.run(
        [sys.executable, str(ROOT / "tools" / "publish.py"), "--confirm", "--config", str(config_path),
         "--only-from", str(listing), "--lock-file", str(lock_file)]
    ).returncode


TRACKED = ["catalog", "tools/events.yaml", "tools/upstream_state.json", "tools/asset_checksums"]


def dirty() -> list[str]:
    out = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--", *TRACKED],
                         capture_output=True, text=True, check=True).stdout
    return [line for line in out.splitlines() if line.strip()]


# --- main -------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="detect and print the plan only")
    mode.add_argument("--dry-run", action="store_true", help="rebuild and gate, upload nothing")
    mode.add_argument("--publish", action="store_true", help="rebuild, gate, publish, record state")
    mode.add_argument("--record", action="store_true",
                      help="write tools/upstream_state.json from the current listing and stop; "
                      "only after a full build of that listing is published")
    parser.add_argument("--snapshot", type=Path, help="working snapshot (default: a temp dir)")
    parser.add_argument("--config", type=Path, default=ROOT / "catalog.publish.yaml")
    parser.add_argument("--events", default="", help="comma-separated upstream ids to rebuild even if unchanged")
    parser.add_argument("--force", action="store_true", help="rebuild every event, changed or not")
    parser.add_argument("--summary", type=Path, help="write the run's outcome here as JSON")
    parser.add_argument("--workers", type=int, default=16)
    parser.add_argument("--lock-wait", type=float, default=900,
                        help="seconds to wait for another writer's publish lock (default 900)")
    args = parser.parse_args()

    config = load_config(args.config)
    snapshot = args.snapshot or Path(tempfile.mkdtemp(prefix="vantor-upstream-"))
    events = build.load_events()
    force = set(filter(None, args.events.split(",")))
    if args.force:
        force |= {ev["upstream_id"] for ev in events}
    if args.record:
        return record(args.snapshot)
    # A reused snapshot is about to be refreshed: its old completion marker
    # must not survive an interruption and vouch for a mixed snapshot.
    (snapshot / "crawl.json").unlink(missing_ok=True)
    # The root as published when this run started, read before anything
    # else: the run refuses to upload if anyone changes it before then.
    args.start_root = published_root(config) if args.publish else None
    # Events a failed sync was uploading when it stopped: rebuilt whatever
    # upstream did since, so the bucket and git agree again.
    args.pending = {"events": {}}
    if args.publish:
        client, bucket, prefix = bucket_client(config)
        args.pending = bucket_lock.read_pending(client, bucket, prefix)
        if args.pending["events"]:
            log(f"note   a failed sync left {', '.join(sorted(args.pending['events']))} pending; rebuilding them")
            force |= pending_events(args.pending, events)
    current = upstream_digests(snapshot)
    state = load_state()
    p = plan(current, state, events, force)
    upstream_now = {e for evs in current.values() for e in evs}
    unresolved = sorted(e for e in args.pending.get("events", {}) if e not in upstream_now)
    summary = {"changed": p["changed"], "new": [e for _, e in p["new"]],
               "removed": [e for _, e in p["removed"]], "published": False, "failed": [], "notices": []}
    for program, event in p["removed"]:
        summary["notices"].append(f"{program} event {event} is gone upstream; it stays at its last build")
    for program, event in p["new"]:
        summary["notices"].append(f"new {program} event {event}")
    if unresolved:
        # A failed run may have left a new index live for an event upstream
        # has since removed: it cannot be rebuilt, so it stays pending and
        # every run fails until a person reconciles it.
        summary["failed"].append("pending-unresolved")
        log(f"error  pending events gone upstream: {', '.join(unresolved)}. Their live items.parquet may "
            "not match the published collection; restore it from versions/ or the tracked checksum, "
            "then remove them from .locks/pending.json")
    log(json.dumps({k: summary[k] for k in ("changed", "new", "removed")}))

    def done(code: int) -> int:
        for n in summary["notices"]:
            log(f"notice {n}")
        if args.summary:
            args.summary.parent.mkdir(parents=True, exist_ok=True)
            args.summary.write_text(json.dumps(summary, indent=2) + "\n")
        return code

    targets = p["changed"] + [e for _, e in p["new"]]
    if not targets:
        log("nothing changed upstream; publishing nothing")
        return done(1 if summary["failed"] else 0)
    if args.check:
        return done(0)

    changes = dirty()
    if changes:
        summary["failed"].append("dirty-tree")
        log("error  the tracked catalog has uncommitted changes; a sync rebuilds from main. "
            "Commit or stash them first:\n  " + "\n  ".join(changes[:10]))
        return done(1)

    if args.publish:
        ahead = bucket_ahead(config)
        if ahead:
            summary["failed"].append("bucket-ahead-of-git")
            log(f"error  the published root says updated {ahead}, newer than git. A run published "
                "and did not commit. Commit its metadata (see README), then rerun.")
            return done(1)

    # Crawl event by event, so one broken upstream event fails alone.
    started = crawl.now()
    urls = {}
    for program, root_url in crawl.ROOTS.items():
        root = json.loads((snapshot / program / "catalog.json").read_text())
        for url in crawl.links(root, root_url, "child"):
            urls[crawl.event_id_of(url)] = (program, url)
    crawled = set()
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for event in targets:
            program, url = urls[event]
            try:
                doc, items = crawl.crawl_event(url, pool)
                crawl.write_event(snapshot / program / event, doc, items)
                crawled.add(event)
                log(f"crawled {program}/{event}: {len(items)} items")
            except Exception as exc:  # noqa: BLE001 - this event fails, the rest go on
                log(f"error  {event}: crawl failed ({exc}); left at its last build")
                summary["failed"].append(event)
    (snapshot / "crawl.json").write_text(json.dumps({"crawled_at": started, "events": sorted(crawled)}) + "\n")

    events_text = EVENTS.read_text()
    groups_before = {f: f.read_bytes() for f in group_files()}
    saved_root = Path(tempfile.mkdtemp(prefix="vantor-saved-"))
    saved: dict[Path, Path | None] = {}
    try:
        rebuild_gate_publish(args, config, snapshot, p, targets, crawled, events,
                             current, summary, saved, saved_root)
    except ArchiveConflict as exc:
        log(f"error  {exc}")
        summary["failed"].append("archive-conflict")
    finally:
        if not summary["published"] and not summary.get("keep_tree"):
            # The root was not published, so git is still level with the
            # bucket's entry point: put back only what this run wrote, so a
            # dry run or a failed run leaves the checkout as it was and can
            # simply be run again.
            for coll_dir, copy in saved.items():
                restore(coll_dir, copy)
            EVENTS.write_text(events_text)
            for f in group_files():
                if f not in groups_before:
                    f.unlink()
            for f, data in groups_before.items():
                f.write_bytes(data)
            for d in sorted({f.parent for f in CATALOG.glob("**/*")} , key=lambda d: -len(d.parts)):
                if d.is_dir() and not any(d.iterdir()):
                    d.rmdir()
            if saved:
                log("restored the working tree")
        shutil.rmtree(saved_root, ignore_errors=True)
    return done(1 if summary["failed"] else 0)


def rebuild_gate_publish(args, config, snapshot, p, targets, crawled, events, current,
                         summary, saved, saved_root) -> None:
    """Add, rebuild, gate and (with --publish) upload. Sets
    summary["published"] once every upload landed, after which the tree must
    stay as published, whatever fails next."""
    tracked_updated = json.loads((CATALOG / "catalog.json").read_text()).get("updated", "")
    added = []
    for program, event in p["new"]:
        if event not in crawled:
            continue
        try:
            entry = new_event_entry(program, event, snapshot)
            clash = slug_clash(entry, events + added)
            if clash:
                raise ValueError(clash)
            added.append(entry)
        except (Exception, SystemExit) as exc:  # noqa: BLE001 - e.g. an unsafe id
            log(f"error  {event}: cannot add ({exc})")
            crawled.discard(event)
            summary["failed"].append(event)
    targets = [t for t in targets if t in crawled]
    if added:
        append_events(added)
        events = build.load_events()
    by_id = {ev["upstream_id"]: ev for ev in events}

    builder = build.Builder(snapshot)
    bucket_listing = tables = None  # loaded once, when the first event needs them
    args.bucket_listing = None
    rebuilt: list[Path] = []
    new_archives: list[Path] = []
    ok: set[str] = set()
    for event in targets:
        ev = by_id[event]
        coll_dir = build.collection_dir(ev)
        saved[coll_dir] = backup(coll_dir, saved_root)
        try:
            old = json.loads((coll_dir / "collection.json").read_text()) if saved[coll_dir] else {}
            restore_thumbnail(coll_dir, config, old)
            # Verify the published index before anything can replace it.
            # A mismatch is another writer, and stops the whole run.
            prior = outgoing(coll_dir, config, old) if old else None
            builder.build(ev)
            again = False
            staged = None
            mine = None
            # Checksums first: they change the index, and the archive
            # decision below must compare the final index with the live one.
            if bucket_listing is None:
                bucket_listing = hash_assets.listing_of(snapshot, set(crawl.ROOTS))
                tables = {pr: hash_assets.load_table(pr) for pr in hash_assets.BUCKETS}
            known = hash_new_assets(coll_dir, bucket_listing, tables)
            have = builder.checksums.get(ev["program"], {})
            missing = {u: h for u, h in known.items() if have.get(u) != h}
            if missing:
                builder.add_checksums(ev["program"], missing)
                builder.build(ev)
            now = json.loads((coll_dir / "collection.json").read_text()).get("assets", {}).get("items", {})
            want = old.get("assets", {}).get("items", {}).get("file:checksum")
            # A live index a failed run of this sync uploaded (the pending
            # record) is its own, not another writer's.
            mine_before = args.pending.get("events", {}).get(event, {}).get("indexes", [])
            if prior and prior[2] and foreign_index(prior[3], want, now.get("file:checksum"), mine_before):
                raise ArchiveConflict(
                    f"{event}: a failed run archived the tracked index, and the live index is "
                    "neither the tracked one nor this run's. Reconcile by hand.")
            if prior and now.get("file:checksum") != want:
                # The index changed: the outgoing one becomes a version.
                # An identical index (a forced rebuild of an unchanged event)
                # archives nothing.
                out, data, already, _ = prior
                stage(out, data)
                staged = (out, old.get("odp:source_updated"))
                mine = None if already else out
                log(f"archived {out.relative_to(CATALOG)}")
                again = True
            if not (coll_dir / "thumbnail.jpg").exists():
                render_thumbnails([ev["slug"]])
                if (coll_dir / "thumbnail.jpg").exists():
                    again = True
                else:
                    summary["notices"].append(f"{event}: no thumbnail rendered; published without one")
            built = json.loads((coll_dir / "collection.json").read_text())
            if built.get("odp:item_count", 0) > 1:  # a one-scene event has no mosaic
                if not render_overview(coll_dir):
                    # Roll the event back so the next run tries again: a
                    # recorded digest would never bring it back.
                    raise RuntimeError("its overview mosaic failed to render")
                again = True
            if again:
                builder.build(ev, staged)  # records the archive, thumbnail and overview
            rebuilt.append(coll_dir)
            args.bucket_listing = bucket_listing
            if mine:
                new_archives.append(mine)  # only once the event built in full
            ok.add(event)
        except ArchiveConflict:
            raise
        except (Exception, SystemExit) as exc:  # noqa: BLE001 - roll back this event, continue
            log(f"error  {event}: {exc}; rolled back to its last build")
            restore(coll_dir, saved[coll_dir])
            summary["failed"].append(event)
    if added:
        # A new event that failed leaves no entry behind.
        failed_new = {e["upstream_id"] for e in added} - ok
        if failed_new:
            events = [e for e in events if e["upstream_id"] not in failed_new]
            text = EVENTS.read_text()
            for e in added:
                if e["upstream_id"] in failed_new:
                    text = re.sub(rf"  - upstream_id: {re.escape(e['upstream_id'])}\n(    .*\n)*", "", text)
            EVENTS.write_text(text)
    build.finish(events)

    if not rebuilt:
        summary["failed"].append("nothing-rebuilt")
        return
    if not gates.gate(rebuilt):
        summary["failed"].append("gate")
        return
    if not args.publish:
        log("dry run: rebuilt and gated, uploaded nothing")
        return

    listing = snapshot / "publish-list.txt"
    listing.write_text("\n".join(publish_list(rebuilt, new_archives)) + "\n")
    ours = (CATALOG / "catalog.json").read_bytes()
    # One writer at a time, CI or by hand: the root check and every upload
    # happen under the bucket lock.
    client, bucket, prefix = bucket_client(config)
    lock_file = snapshot / "publish-lock.json"
    lock_file.unlink(missing_ok=True)  # an old run's handle must never be released as ours
    try:
        handle = bucket_lock.acquire(client, bucket, prefix, wait=args.lock_wait)
    except bucket_lock.LockHeld as exc:
        log(f"error  {exc}; uploaded nothing")
        summary["failed"].append("locked")
        return
    # The file always holds the newest handle: this run and publish.py both
    # save it after every renewal, so the release below uses the live ETag.
    handle.save(lock_file)
    try:
        publish_locked(args, config, listing, ours, tracked_updated, rebuilt, ok, current,
                       summary, client, bucket, prefix, lock_file)
    finally:
        try:
            handle = bucket_lock.Handle.load(lock_file)
            if not bucket_lock.release(client, bucket, handle):
                summary["notices"].append("the publish lock was no longer this run's when it ended")
        except Exception as exc:  # noqa: BLE001 - it expires on its own
            summary["notices"].append(f"could not release the publish lock ({exc}); it expires on its own")


def publish_locked(args, config, listing, ours, tracked_updated, rebuilt, ok, current, summary,
                   client, bucket, prefix, lock_file) -> None:
    handle = bucket_lock.Handle.load(lock_file)
    # Another sync may have failed part way since this run read the pending
    # record: its events would be lost if this run replaced the record.
    try:
        fresh, pending_etag = bucket_lock.read_pending_versioned(client, bucket, prefix)
    except Exception as exc:  # noqa: BLE001 - without it no record can be kept
        log(f"error  cannot read the pending record ({exc}); uploaded nothing")
        summary["failed"].append("publish-refused")
        return
    if fresh != args.pending:
        log("error  another sync left pending uploads during this run; uploaded nothing. "
            "Run the sync again: it rebuilds those events first")
        summary["failed"].append("pending-changed")
        return
    try:
        before = published_root(config)
    except Exception as exc:  # noqa: BLE001 - without it no failure can be judged
        log(f"error  cannot read the published root before publishing ({exc}); uploaded nothing")
        summary["failed"].append("publish-refused")
        return
    if before != args.start_root or (
            before is not None and json.loads(before).get("updated", "") > tracked_updated):
        # Another writer published while this run crawled and built: its
        # root is newer than the one this run started from.
        log("error  the published root moved on during this run; uploaded nothing. "
            "Commit that run's changes, then sync again")
        summary["failed"].append("bucket-ahead-of-git")
        return
    # Record what is about to land, before anything does: a run that fails
    # part way leaves this, and the next sync reconciles those events.
    pending = {"events": {e: v for e, v in args.pending.get("events", {}).items() if e not in ok}}
    for coll_dir in rebuilt:
        coll = json.loads((coll_dir / "collection.json").read_text())
        event = coll.get("odp:event_id")
        if event in ok:
            # Every index a failed run may have left live, not just this one:
            # if this run fails before its index lands, an older one stays.
            earlier = args.pending.get("events", {}).get(event, {}).get("indexes", [])
            new = coll.get("assets", {}).get("items", {}).get("file:checksum")
            pending["events"][event] = {"indexes": sorted({*earlier, *([new] if new else [])})}
    try:
        _, pending_etag = bucket_lock.write_pending(client, bucket, prefix, handle, pending,
                                                    save=lambda h: h.save(lock_file), expect=pending_etag)
    except bucket_lock.LockHeld as exc:
        log(f"error  {exc}; uploaded nothing")
        summary["failed"].append("locked")
        return
    code = publish(args.config, listing, lock_file)
    if code == 3 or code < 0:
        # Some objects may have landed (3), or publish.py was killed (< 0)
        # at an unknown point. The root goes last and alone, so if the root
        # changed to this run's, everything else landed and only the answer
        # was lost. A root already equal to ours before the run proves
        # nothing, and neither does a root nobody can read.
        try:
            after = published_root(config)
        except Exception as exc:  # noqa: BLE001 - outcome unknown
            log(f"error  publish failed and the published root cannot be read ({exc}); "
                "keeping this run's metadata in the tree for reconciliation")
            summary["failed"].append("publish-unverified")
            summary["keep_tree"] = True
            # The kept metadata may carry checksums hashed this run: put
            # them in the tracked tables, so recovery commits them too.
            promote_published(rebuilt, args.bucket_listing)
            return
        if after == ours and before != ours:
            log("note   publish.py reported a failure, but the published root changed to "
                "this run's; treating the run as published")
            code = 0
    if code != 0:
        # publish.py uploads the root catalog last, alone, so a failed run
        # never moved it: the bucket is not ahead of git. Rolling the tree
        # back lets the same command run again; it rebuilds the same events,
        # reuses an archive that already landed (its bytes are checked) and
        # uploads the rest.
        summary["failed"].append("publish" if code == 3 or code < 0 else "publish-refused")
        return
    summary["published"] = True
    write_state(current, ok, load_state())
    promote_published(rebuilt, args.bucket_listing)  # committed with the published metadata
    try:
        handle = bucket_lock.Handle.load(lock_file)
        left = {"events": {e: v for e, v in pending["events"].items() if e not in ok}}
        bucket_lock.write_pending(client, bucket, prefix, handle, left, save=lambda h: h.save(lock_file),
                                  expect=pending_etag)
    except Exception as exc:  # noqa: BLE001 - published; the next run only rebuilds them once more
        summary["notices"].append(f"could not clear the pending record ({exc}); the next sync rebuilds "
                                  "those events once more")


def record(snapshot: Path | None) -> int:
    """Write the state for a full build published by hand, from the very
    listing that build used, after checking the listing is not newer than
    the crawl."""
    if snapshot is None or not (snapshot / "crawl.json").exists():
        sys.exit("--record needs --snapshot: the snapshot the published build was made from")
    crawled_at = json.loads((snapshot / "crawl.json").read_text())["crawled_at"]
    current = upstream_digests(snapshot, relist=False)
    late = [e for evs in current.values() for e, i in evs.items()
            if (i["source_updated"] or "") > crawled_at]
    if late:
        sys.exit(f"the listing shows changes after the crawl ({', '.join(late)}); recrawl them first")
    crawl_info = json.loads((snapshot / "crawl.json").read_text())
    if "events" in crawl_info:
        partial = [e for evs in current.values() for e in evs if e not in crawl_info["events"]]
        if partial:
            sys.exit(f"the snapshot's crawl did not fetch {', '.join(partial)}; --record needs a full crawl")
    stale = []
    for evs in current.values():
        for e in evs:
            path = build.collection_dir_for(e) / "collection.json"
            # Built from this crawl, or synced after it.
            if not path.exists() or json.loads(path.read_text())["updated"] < crawled_at:
                stale.append(e)
    if stale:
        sys.exit(f"no build from this crawl on disk for {', '.join(stale)}")
    write_state(current, None)
    log(f"recorded {sum(len(v) for v in current.values())} events in {STATE.relative_to(ROOT)}")
    return 0


def write_state(current: dict, ok: set[str] | None, previous: dict | None = None) -> None:
    """Record the hashes of what is now published. With ok=None every event
    is recorded (bootstrap); otherwise only the events this run published
    change, so a failed one is retried tomorrow."""
    programs = json.loads(json.dumps((previous or {}).get("programs", {})))
    for program, evs in current.items():
        dest = programs.setdefault(program, {})
        for event, info in evs.items():
            if ok is None or event in ok:
                dest[event] = info
    STATE.write_text(json.dumps({"programs": programs}, indent=1, sort_keys=True) + "\n")


if __name__ == "__main__":
    sys.exit(main())
