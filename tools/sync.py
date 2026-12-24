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
import crawl_upstream as crawl  # noqa: E402
from publish import load_config  # noqa: E402

STATE = ROOT / "tools" / "upstream_state.json"
EVENTS = ROOT / "tools" / "events.yaml"
CATALOG = ROOT / "catalog"

# Only these are copied into the gate tree, beside the pruned catalog.
GATE_FILES = ["tests", "tools", "docs", "catalog.publish.yaml", "requirements.txt"]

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

def upstream_digests(snapshot: Path) -> dict[str, dict[str, dict]]:
    """{program: {event: {"digest", "source_updated"}}} from a fresh listing.

    Only events the upstream root catalog links are reported. The digest
    covers the key and ETag of every .json object under the event's prefix,
    so a new, changed or deleted item or collection changes it.
    """
    out: dict[str, dict[str, dict]] = {}
    for program, root_url in crawl.ROOTS.items():
        pdir = snapshot / program
        pdir.mkdir(parents=True, exist_ok=True)
        root = crawl.fetch_json(root_url)
        (pdir / "catalog.json").write_text(json.dumps(root, indent=1))
        n = crawl.list_sizes(root_url, pdir / "sizes.tsv")
        log(f"listed {program}: {n:,} objects")
        lines: dict[str, list[str]] = {}
        modified: dict[str, str] = {}
        for line in (pdir / "sizes.tsv").read_text().splitlines():
            url, _size, etag, stamp = line.split("\t")
            if not url.endswith(".json") or "/events/" not in url:
                continue
            rel = unquote(url).split("/events/", 1)[1]
            event = rel.split("/", 1)[0]
            lines.setdefault(event, []).append(f"{rel}\t{etag}")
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

def guess_year(event: str, program: str, first_datetime: str | None) -> int:
    m = re.search(r"(20\d\d)", event)
    if m:
        return int(m.group(1))
    m = re.search(r"(?<!\d)(1\d|2\d)(?!\d)", event)  # "Flooding-May24", "volcano-indonesia21"
    if m:
        return 2000 + int(m.group(1))
    if first_datetime:
        return int(first_datetime[:4])
    return datetime.now(timezone.utc).year


def new_event_entry(program: str, event: str, snapshot: Path) -> dict:
    src = snapshot / program / event
    upstream = json.loads((src / "collection.json").read_text())
    first = None
    with (src / "items.jsonl").open() as fh:
        line = fh.readline()
        if line:
            first = build.rfc3339(json.loads(line)["item"]["properties"]["datetime"])
    title = (upstream.get("title") or "").strip()
    if not title or title == event:
        title = event.replace("-", " ").replace("_", " ")
    lowered = event.lower()
    hazard = next((h for k, h in HAZARDS if k in lowered), "disaster")
    return {
        "upstream_id": event,
        "program": program,
        "slug": build.safe_component(lowered, "collection id"),
        "title": title,
        "year": guess_year(event, program, first),
        "hazard": hazard,
        "added_by": "tools/sync.py",
    }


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


def public_url(config: dict, path: Path) -> str:
    rel = path.relative_to(ROOT / config["publish_dir"]).as_posix()
    return f"{config['public_base'].rstrip('/')}/{rel}"


def stage_archive(coll_dir: Path, config: dict) -> Path | None:
    """Download the published items.parquet into versions/, checked against
    the checksum the tracked collection.json records. None when there is no
    index to archive (a single-scene event, or a first build)."""
    path = coll_dir / "collection.json"
    if not path.exists():
        return None
    coll = json.loads(path.read_text())
    asset = coll.get("assets", {}).get("items")
    if not asset:
        return None
    label = coll["updated"][:10]
    versions = coll_dir / "versions"
    taken = {k[len("version-"):] for k in coll["assets"] if k.startswith("version-")}
    n = 1
    while (label if n == 1 else f"{label}-{n}") in taken:
        n += 1
    label = label if n == 1 else f"{label}-{n}"
    data = fetch(public_url(config, coll_dir / "items.parquet"))
    if data is None:
        raise RuntimeError(f"{coll_dir.name}: the published items.parquet is missing")
    got = "1220" + hashlib.sha256(data).hexdigest()
    if got != asset["file:checksum"]:
        raise RuntimeError(
            f"{coll_dir.name}: the published items.parquet does not match collection.json "
            f"({got} != {asset['file:checksum']}). Another process wrote to the bucket; find it first."
        )
    versions.mkdir(exist_ok=True)
    out = versions / f"items-{label}.parquet"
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


def render_thumbnails(slugs: list[str]) -> None:
    if not slugs:
        return
    subprocess.run(
        [sys.executable, str(ROOT / "tools" / "thumbnails.py"), "--only", ",".join(slugs)],
        check=False,
    )


# --- gate -------------------------------------------------------------------

def gate(rebuilt: list[Path]) -> bool:
    """Run tests/run_all.py on a copy holding only the rebuilt collections.

    The other collections' item JSON is not on this runner (it is gitignored
    and published), so their links cannot be checked here. They are dropped
    from the copy, with the child links that point at them.
    """
    keep = {p.resolve() for p in rebuilt}
    with tempfile.TemporaryDirectory(prefix="vantor-gate-") as tmp:
        tree = Path(tmp)
        for name in GATE_FILES:
            src = ROOT / name
            if src.is_dir():
                shutil.copytree(src, tree / name, ignore=shutil.ignore_patterns("__pycache__"))
            elif src.exists():
                shutil.copy2(src, tree / name)
        shutil.copytree(CATALOG, tree / "catalog", ignore=lambda d, names: [
            n for n in names
            if (Path(d) / n / "collection.json").exists() and (Path(d) / n).resolve() not in keep
        ])
        prune(tree / "catalog")
        log(f"gate: {len(rebuilt)} rebuilt collection(s) in {tree}")
        return subprocess.run([sys.executable, str(tree / "tests" / "run_all.py")]).returncode == 0


def prune(catalog_dir: Path) -> None:
    """Drop child links to targets that are not in the copy, deepest first,
    and catalogs left with no children."""
    cats = sorted(catalog_dir.glob("**/catalog.json"), key=lambda p: -len(p.parts))
    for path in cats:
        doc = json.loads(path.read_text())
        doc["links"] = [
            link for link in doc["links"]
            if link["rel"] != "child" or (path.parent / link["href"]).exists()
        ]
        if path.parent != catalog_dir and not any(link["rel"] == "child" for link in doc["links"]):
            shutil.rmtree(path.parent)
            continue
        path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")


# --- publish ----------------------------------------------------------------

def bucket_ahead(config: dict) -> str | None:
    """The published root's `updated`, when it is newer than the tracked one:
    a run published and its commit never landed."""
    data = fetch(public_url(config, CATALOG / "catalog.json"))
    if data is None:
        return None
    remote = json.loads(data).get("updated", "")
    local = json.loads((CATALOG / "catalog.json").read_text()).get("updated", "")
    return remote if remote > local else None


def versions_already_published(config: dict, staged: list[Path]) -> list[str]:
    clash = []
    for path in staged:
        if fetch(public_url(config, path)) is not None:
            clash.append(path.relative_to(CATALOG).as_posix())
    return clash


def publish(config_path: Path) -> bool:
    return subprocess.run(
        [sys.executable, str(ROOT / "tools" / "publish.py"), "--confirm", "--config", str(config_path)]
    ).returncode == 0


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
    args = parser.parse_args()

    config = load_config(args.config)
    snapshot = args.snapshot or Path(tempfile.mkdtemp(prefix="vantor-upstream-"))
    events = build.load_events()
    force = set(filter(None, args.events.split(",")))
    if args.force:
        force |= {ev["upstream_id"] for ev in events}
    current = upstream_digests(snapshot)
    if args.record:
        write_state(current, None)
        log(f"recorded {sum(len(v) for v in current.values())} events in {STATE.relative_to(ROOT)}")
        return 0
    state = load_state()
    p = plan(current, state, events, force)
    summary = {"changed": p["changed"], "new": [e for _, e in p["new"]],
               "removed": [e for _, e in p["removed"]], "published": False, "failed": [], "notices": []}
    for program, event in p["removed"]:
        summary["notices"].append(f"{program} event {event} is gone upstream; it stays at its last build")
    for program, event in p["new"]:
        summary["notices"].append(f"new {program} event {event}")
    log(json.dumps({k: summary[k] for k in ("changed", "new", "removed")}))

    def done(code: int) -> int:
        for n in summary["notices"]:
            log(f"notice {n}")
        if args.summary:
            args.summary.write_text(json.dumps(summary, indent=2) + "\n")
        return code

    targets = p["changed"] + [e for _, e in p["new"]]
    if not targets:
        log("nothing changed upstream; publishing nothing")
        return done(0)
    if args.check:
        return done(0)

    if args.publish:
        ahead = bucket_ahead(config)
        if ahead:
            summary["failed"].append("bucket-ahead-of-git")
            log(f"error  the published root says updated {ahead}, newer than git. A run published "
                "and did not commit. Commit its metadata (see README), then rerun.")
            return done(1)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        crawl.crawl(snapshot, pool, set(targets), list_buckets=False)

    added = [new_event_entry(program, event, snapshot) for program, event in p["new"]]
    if added:
        append_events(added)
        events = build.load_events()
    by_id = {ev["upstream_id"]: ev for ev in events}

    subprocess.run([sys.executable, str(ROOT / "tools" / "fetch_thumbnails.py")], check=False)
    builder = build.Builder(snapshot)
    rebuilt: list[Path] = []
    staged: list[Path] = []
    ok: set[str] = set()
    saved_root = Path(tempfile.mkdtemp(prefix="vantor-saved-"))
    for event in targets:
        ev = by_id[event]
        coll_dir = build.collection_dir(ev)
        saved = backup(coll_dir, saved_root)
        try:
            archive = stage_archive(coll_dir, config) if saved else None
            builder.build(ev)
            if not (coll_dir / "thumbnail.jpg").exists():
                render_thumbnails([ev["slug"]])
                if (coll_dir / "thumbnail.jpg").exists():
                    builder.build(ev)
                else:
                    summary["notices"].append(f"{event}: no thumbnail rendered; published without one")
            if archive:
                staged.append(archive)
            rebuilt.append(coll_dir)
            ok.add(event)
        except (Exception, SystemExit) as exc:  # noqa: BLE001 - roll back this event, continue
            log(f"error  {event}: {exc}; rolled back to its last build")
            restore(coll_dir, saved)
            summary["failed"].append(event)
    if added:
        # A new event that failed leaves no entry behind.
        failed_new = {e["upstream_id"] for e in added} - ok
        if failed_new:
            kept = [e for e in events if e["upstream_id"] not in failed_new]
            text = EVENTS.read_text()
            for e in added:
                if e["upstream_id"] in failed_new:
                    text = re.sub(rf"  - upstream_id: {re.escape(e['upstream_id'])}\n(    .*\n)*", "", text)
            EVENTS.write_text(text)
            events = kept
    build.finish(events)

    if not rebuilt:
        return done(1)
    if not gate(rebuilt):
        summary["failed"].append("gate")
        return done(1)
    if not args.publish:
        log("dry run: rebuilt and gated, uploaded nothing")
        return done(1 if summary["failed"] else 0)

    clash = versions_already_published(config, staged)
    if clash:
        summary["failed"].append("version-clash")
        log(f"error  refusing to overwrite published archives: {', '.join(clash)}")
        return done(1)
    if not publish(args.config):
        summary["failed"].append("publish")
        return done(1)
    summary["published"] = True
    write_state(current, ok, load_state())
    return done(1 if summary["failed"] else 0)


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
