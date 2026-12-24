#!/usr/bin/env python3
"""Crawl the two upstream STAC catalogs into a local snapshot.

The Vantor Open Data Program publishes two static STAC trees on public S3:

- https://vantor-opendata.s3.amazonaws.com/events/catalog.json (2026 events)
- https://maxar-opendata.s3.amazonaws.com/events/catalog.json (legacy Maxar)

This script follows every `child` and `item` link from each root and writes
one directory per event under the snapshot directory:

    <snapshot>/<program>/<event-id>/collection.json   the upstream event collection
    <snapshot>/<program>/<event-id>/items.jsonl       one upstream item per line
    <snapshot>/<program>/sizes.tsv                    object URL and size, from a bucket listing

Each line of items.jsonl is {"href": <absolute item URL>, "item": <item JSON>}.
The absolute URL is kept because the asset hrefs in the legacy Maxar items are
relative to it.

Nothing is copied except STAC JSON. The imagery stays where it is.

Usage:
    python3 tools/crawl_upstream.py --snapshot ../work/upstream [--workers 16]
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin

ROOTS = {
    "vantor": "https://vantor-opendata.s3.amazonaws.com/events/catalog.json",
    "maxar": "https://maxar-opendata.s3.amazonaws.com/events/catalog.json",
}

USER_AGENT = "portolan-mirror-crawler/1.0"


def fetch_json(url: str, attempts: int = 5) -> dict:
    """GET a JSON document, retrying transient failures with backoff."""
    for attempt in range(attempts):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read())
        except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:
            if isinstance(exc, urllib.error.HTTPError) and exc.code == 404:
                raise
            if attempt == attempts - 1:
                raise
            time.sleep(2**attempt)
    raise RuntimeError("unreachable")


def list_sizes(root_url: str, out: Path) -> int:
    """Write "<url>\t<bytes>" for every object under events/ in the bucket.

    One anonymous ListObjectsV2 call per 1,000 keys. The sizes become
    file:size on the item assets, so nobody has to HEAD 150,000 COGs.
    """
    bucket_url = root_url.split("/events/")[0]
    ns = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}
    token = None
    count = 0
    with out.open("w") as fh:
        while True:
            query = "list-type=2&prefix=events/&max-keys=1000"
            if token:
                query += "&continuation-token=" + urllib.parse.quote(token, safe="")
            req = urllib.request.Request(f"{bucket_url}/?{query}", headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=120) as resp:
                tree = ET.fromstring(resp.read())
            for obj in tree.findall("s3:Contents", ns):
                key = obj.findtext("s3:Key", namespaces=ns)
                size = obj.findtext("s3:Size", namespaces=ns)
                fh.write(f"{bucket_url}/{urllib.parse.quote(key)}\t{size}\n")
                count += 1
            if tree.findtext("s3:IsTruncated", namespaces=ns) != "true":
                return count
            token = tree.findtext("s3:NextContinuationToken", namespaces=ns)


def links(doc: dict, base: str, rel: str) -> list[str]:
    """Absolute hrefs of every link with this rel."""
    return [urljoin(base, link["href"]) for link in doc.get("links", []) if link.get("rel") == rel]


def crawl_event(collection_url: str, pool: ThreadPoolExecutor) -> tuple[dict, list[dict]]:
    """The event collection and every item reachable beneath it.

    Legacy Maxar events nest acquisition collections under the event, so this
    walks `child` links breadth-first and gathers `item` links at every level.
    """
    event = fetch_json(collection_url)
    item_urls: list[str] = []
    frontier = [(collection_url, event)]
    seen = {collection_url}
    while frontier:
        next_frontier = []
        for url, doc in frontier:
            item_urls.extend(links(doc, url, "item"))
        child_urls = [c for url, doc in frontier for c in links(doc, url, "child") if c not in seen]
        seen.update(child_urls)
        for child_url, child in zip(child_urls, pool.map(fetch_json, child_urls)):
            next_frontier.append((child_url, child))
        frontier = next_frontier
    unique = list(dict.fromkeys(item_urls))
    items = [{"href": u, "item": doc} for u, doc in zip(unique, pool.map(fetch_json, unique))]
    return event, items


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--snapshot", required=True, type=Path)
    parser.add_argument("--workers", type=int, default=16)
    parser.add_argument("--only", help="crawl one event id only")
    args = parser.parse_args()

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for program, root_url in ROOTS.items():
            root = fetch_json(root_url)
            out_root = args.snapshot / program
            out_root.mkdir(parents=True, exist_ok=True)
            (out_root / "catalog.json").write_text(json.dumps(root, indent=1))
            if not args.only:
                n = list_sizes(root_url, out_root / "sizes.tsv")
                print(f"listed {program}: {n} objects", flush=True)
            for collection_url in links(root, root_url, "child"):
                event_id = collection_url.rstrip("/").split("/")[-2]
                if args.only and event_id != args.only:
                    continue
                out = out_root / event_id
                if (out / "items.jsonl").exists() and not args.only:
                    print(f"skip   {program}/{event_id} (already crawled)")
                    continue
                event, items = crawl_event(collection_url, pool)
                out.mkdir(parents=True, exist_ok=True)
                (out / "collection.json").write_text(json.dumps(event, indent=1))
                tmp = out / "items.jsonl.tmp"
                with tmp.open("w") as fh:
                    for row in items:
                        fh.write(json.dumps(row, separators=(",", ":")) + "\n")
                tmp.rename(out / "items.jsonl")
                print(f"ok     {program}/{event_id}: {len(items)} items", flush=True)
    # The sync time, written to `updated` on every collection (PORTO-CORE-057).
    if not args.only:
        stamp = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
        (args.snapshot / "crawl.json").write_text(json.dumps({"crawled_at": stamp}) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
