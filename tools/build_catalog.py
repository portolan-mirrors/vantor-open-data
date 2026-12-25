#!/usr/bin/env python3
"""Build the Portolan catalog tree from the upstream snapshot.

Reads the snapshot that tools/crawl_upstream.py wrote and the curated event
table in tools/events.yaml. Writes, under catalog/:

    vantor/catalog.json, README.md, AGENTS.md              2026 Vantor events
    vantor/<slug>/collection.json, README.md, AGENTS.md
    maxar/catalog.json, README.md, AGENTS.md               legacy Maxar events
    maxar/<year>/catalog.json, README.md, AGENTS.md
    maxar/<year>/<slug>/collection.json, README.md, AGENTS.md

and, untracked by git (they go to the bucket only):

    <collection>/<item-id>/<item-id>.json                  one item per scene
    <collection>/items.parquet                             stac-geoparquet mirror

The root catalog/catalog.json, README.md and AGENTS.md are hand-written. The
build only sets the root's `updated` to the newest collection `updated`.

With --events, only those events are rebuilt from the snapshot. The
subcatalogs are always regenerated, from every collection.json on disk, so a
partial rebuild (tools/sync.py) leaves the other collections as they were.
An event in tools/events.yaml that the snapshot lacks keeps its last build.
An upstream event that tools/events.yaml lacks is reported, not built.

Every asset href points at the publisher's own bucket. No imagery is copied.

Usage (portolan-cli's Python has stac_geoparquet, geoparquet_io and pyarrow):
    ~/.local/share/uv/tools/portolan-cli/bin/python tools/build_catalog.py \
        --snapshot ../work/upstream [--events ID,ID]
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urljoin

import yaml

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog"
PUBLIC_BASE = "https://data.source.coop/portolan-mirrors/vantor-open-data"
HUMAN_BASE = "https://source.coop/portolan-mirrors/vantor-open-data"
REPO = "https://github.com/portolan-mirrors/vantor-open-data"
CONTACT = "nissim@radiant.earth"
PORTOLAN_SCHEMA = "https://schemas.portolan-sdi.org/portolan/v0.3.0/schema.json"
FILE_SCHEMA = "https://stac-extensions.github.io/file/v2.1.0/schema.json"
LICENSE = "CC-BY-NC-4.0"
LICENSE_URL = "https://creativecommons.org/licenses/by-nc/4.0/"
NC_KEYWORDS = ["non-commercial", "license:noncommercial", LICENSE]
JSON = "application/json"
MD = "text/markdown"
HTML = "text/html"
COG = "image/tiff; application=geotiff; profile=cloud-optimized"
PARQUET = "application/vnd.apache.parquet"

PROGRAMS = {
    "vantor": {
        "name": "Vantor Open Data Program",
        "short": "Vantor",
        "bucket": "s3://vantor-opendata",
        "root": "https://vantor-opendata.s3.amazonaws.com/events/catalog.json",
        "license_txt": "https://vantor-opendata.s3.amazonaws.com/LICENSE.TXT",
        "aws": "https://registry.opendata.aws/vantor-open-data/",
        "attribution": "Imagery © Vantor, CC BY-NC 4.0",
        "copyright": "Vantor",
        "producer": {
            "name": "Vantor",
            "description": "Formerly Maxar Technologies. Releases pre- and post-event "
            "satellite imagery of sudden-onset disasters through its Open Data Program, "
            "and is the copyright holder and licensor.",
            "roles": ["producer", "licensor"],
            "url": "https://vantor.com/company/open-data-program/",
        },
        "format": "full-strip Cloud-Optimized GeoTIFFs, one per acquisition",
    },
    "maxar": {
        "name": "Maxar Open Data Program",
        "short": "Maxar",
        "bucket": "s3://maxar-opendata",
        "root": "https://maxar-opendata.s3.amazonaws.com/events/catalog.json",
        "license_txt": "https://maxar-opendata.s3.amazonaws.com/LICENSE.TXT",
        "aws": "https://registry.opendata.aws/maxar-open-data/",
        "attribution": "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0",
        "copyright": "Maxar Intelligence",
        "producer": {
            "name": "Maxar Intelligence (now Vantor)",
            "description": "Released this event imagery through the Maxar Open Data "
            "Program before the company became Vantor, and is named as copyright holder "
            "in the bucket's LICENSE.TXT.",
            "roles": ["producer", "licensor"],
            "url": "https://vantor.com/company/open-data-program/",
        },
        "format": "Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition",
    },
}

HOST = {
    "name": "Portolan Mirrors",
    "description": "Mirrors the STAC metadata of both programs as one Portolan catalog, "
    "with generated item JSON and stac-geoparquet item indexes. The imagery stays in the "
    "publisher's AWS Open Data buckets and is linked in place.",
    "roles": ["processor", "host"],
    "url": REPO,
    "email": CONTACT,
}

STANDARD_MASK_ROLES = {"data-mask", "cloud", "cloud-shadow", "water-mask", "saturation", "terrain-shadow"}


def multihash(path: Path) -> str:
    return "1220" + hashlib.sha256(path.read_bytes()).hexdigest()


def rfc3339(value: str) -> str:
    """Normalise '2021-05-07 19:02:56Z' and friends to RFC 3339."""
    value = value.strip().replace(" ", "T")
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    dt = dt.astimezone(timezone.utc)
    text = dt.isoformat().replace("+00:00", "Z")
    return text


SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")


def safe_component(value: str, what: str) -> str:
    """An upstream-controlled id that is about to become a path component."""
    if not SAFE_ID.match(value) or ".." in value:
        raise SystemExit(f"refusing unsafe {what} {value!r}: not a single plain path component")
    return value


def item_id(program: str, upstream: dict) -> str:
    if program == "vantor":
        return safe_component(upstream["id"], "item id")
    p = upstream["properties"]
    # Upstream ids are "<utm zone>/<quadkey>/<catalog id>". The quadkey grid is
    # per UTM zone, so the zone stays in the id.
    return safe_component(f"{p['catalog_id']}-z{p['utm_zone']}-{p['quadkey']}", "item id")


ASSET_DESCRIPTIONS = {
    "pan_analytic": "Panchromatic image, one band. The finest-resolution analytic asset of the tile.",
    "ms_analytic": "Multispectral image. eo:bands lists the bands, which differ by satellite.",
    "data-mask": "Polygons of the part of the tile that holds valid image data, as GeoPackage.",
    "thumbnail": "Preview image from the publisher.",
}


def asset_description(key: str, asset: dict) -> str | None:
    """A one-line description, built from the key and the upstream title."""
    if asset.get("description"):
        return asset["description"]
    if key == "visual":
        bands = asset.get("eo:bands") or []
        if len(bands) == 1:
            return "Display-ready panchromatic image, one band, the asset to show on a map."
        if len(bands) == 3:
            return "Display-ready RGB image, three bands (see eo:bands), the asset to show on a map."
        return "Display-ready image, the asset to show on a map."
    if key in ASSET_DESCRIPTIONS:
        return ASSET_DESCRIPTIONS[key]
    title = asset.get("title") or key
    if asset.get("type") == "application/geopackage+sqlite3":
        return f"{title}, a Maxar ARD vector mask as GeoPackage."
    return f"{title}, a Maxar ARD raster mask as COG."


def asset_roles(key: str, asset: dict) -> list[str]:
    roles = list(asset.get("roles") or [])
    if key == "visual":
        return ["visual"]
    if key in ("pan_analytic", "ms_analytic"):
        return ["data"]
    if key == "thumbnail":
        return ["thumbnail"]
    # Masks and derived vectors are sidecars, not the primary data. Keep the
    # upstream semantic role where it is a STAC best-practice role.
    kept = [r for r in roles if r in STANDARD_MASK_ROLES or r.startswith("building")]
    return kept + ["metadata"]


PROJ_V1 = "https://stac-extensions.github.io/projection/v1.0.0/schema.json"
PROJ_V2 = "https://stac-extensions.github.io/projection/v2.0.0/schema.json"
RASTER_V11 = "https://stac-extensions.github.io/raster/v1.1.0/schema.json"
CLASS_V11 = "https://stac-extensions.github.io/classification/v1.1.0/schema.json"
CLASS_V2 = "https://stac-extensions.github.io/classification/v2.0.0/schema.json"


def load_sizes(snap: Path, program: str) -> dict[str, int]:
    """Object sizes from the bucket listing the crawler wrote."""
    sizes = {}
    path = snap / program / "sizes.tsv"
    if not path.exists():
        print(f"note   no {path}; item assets get no file:size", file=sys.stderr)
        return sizes
    for line in path.read_text().splitlines():
        url, size = line.split("\t")[:2]
        sizes[unquote(url)] = int(size)
    return sizes


MD5_ETAG = re.compile(r"^[0-9a-f]{32}$")


def load_checksums(snap: Path, program: str) -> dict[str, str]:
    """file:checksum multihashes from the bucket listing's ETags.

    S3 gives a single-part upload's MD5 as its ETag, so those objects get an
    MD5 multihash (code 0xd5, 16 bytes) without a download. A multipart
    ETag (`<hex>-<parts>`) is no digest of the bytes: those objects take
    the SHA-256 that tools/hash_assets.py streamed and recorded in
    tools/asset_checksums/, while the object keeps that ETag.
    """
    import hash_assets

    out: dict[str, str] = {}
    path = snap / program / "sizes.tsv"
    if not path.exists():
        return out
    listing: dict[str, tuple[int, str]] = {}
    for line in path.read_text().splitlines():
        cols = line.split("\t")
        if len(cols) < 3:
            continue
        etag = cols[2].strip().strip('"').lower()
        listing[unquote(cols[0])] = (int(cols[1]), etag)
        if MD5_ETAG.match(etag) and int(cols[1]) > 0:
            out[unquote(cols[0])] = "d50110" + etag  # varint(0xd5) = d5 01, length 0x10
    out.update(hash_assets.checksums(program, listing))
    return out


def load_source_updated(snap: Path, program: str) -> dict[str, str]:
    """The newest LastModified of each event's STAC JSON in the bucket listing:
    when the publisher last touched the event's metadata."""
    out: dict[str, str] = {}
    path = snap / program / "sizes.tsv"
    if not path.exists():
        return out
    for line in path.read_text().splitlines():
        cols = line.split("\t")
        if len(cols) < 4 or not cols[0].endswith(".json") or "/events/" not in cols[0]:
            continue
        event = unquote(cols[0]).split("/events/", 1)[1].split("/", 1)[0]
        stamp = cols[3].replace(".000Z", "Z")
        if stamp > out.get(event, ""):
            out[event] = stamp
    return out


def upgrade_projection(obj: dict) -> None:
    """projection v1.0 `proj:epsg` becomes v2.0 `proj:code`."""
    if "proj:epsg" in obj:
        epsg = obj.pop("proj:epsg")
        obj["proj:code"] = f"EPSG:{epsg}" if epsg is not None else None


def move_classes(asset: dict) -> None:
    """Upstream puts classification:classes inside raster:bands with no title.

    The classification extension reads them from the asset, and each class
    needs a title. The upstream description becomes the title.
    """
    bands = asset.get("raster:bands")
    if not bands or len(bands) != 1 or set(bands[0]) != {"classification:classes"}:
        return
    classes = []
    for c in bands[0]["classification:classes"]:
        c = dict(c)
        c.setdefault("title", c.get("description") or c.get("name"))
        classes.append(c)
    asset["classification:classes"] = classes
    del asset["raster:bands"]


def normalise_item(program: str, slug: str, href: str, upstream: dict, sizes: dict[str, int],
                   checksums: dict[str, str] | None = None) -> dict:
    up = json.loads(json.dumps(upstream))
    iid = item_id(program, up)
    props = up["properties"]
    props["datetime"] = rfc3339(props["datetime"])
    for key in ("ingestion_datetime", "published"):
        if key in props:
            props[key] = rfc3339(props[key])
    props["license"] = LICENSE
    props["keywords"] = list(dict.fromkeys([*(props.get("keywords") or []), *NC_KEYWORDS]))
    if "platform" not in props and props.get("vehicle_name"):
        # Vantor items name the satellite in vehicle_name only. Copy it to the
        # STAC common `platform` field so one query works across both programs.
        props["platform"] = props["vehicle_name"]
    props.setdefault("title", f"{PROGRAMS[program]['short']} scene {iid}")
    props.pop("odp:missing_assets", None)
    assets = {}
    missing = []
    bucket = PROGRAMS[program]["root"].split("/events/", 1)[0] + "/"
    for key, asset in up["assets"].items():
        a = dict(asset)
        a["href"] = urljoin(href, a["href"])
        if sizes and a["href"].startswith(bucket) and unquote(a["href"]) not in sizes:
            # The bucket listing has no such object: the href answers 404.
            # Dropped, and named in odp:missing_assets, rather than linked.
            missing.append(key)
            continue
        a["roles"] = asset_roles(key, asset)
        size = sizes.get(unquote(a["href"]))
        if size:
            a["file:size"] = size
        digest = (checksums or {}).get(unquote(a["href"]))
        if digest:
            a["file:checksum"] = digest
        if a.get("eo:bands") == []:
            del a["eo:bands"]  # some upstream ARD items carry an empty list, invalid in eo v1.0
        upgrade_projection(a)
        move_classes(a)
        if a.get("type") == "image/jpg":
            a["type"] = "image/jpeg"
        assets[key] = a
    if "eo:bands" in props and "visual" in assets:
        # eo v1.0 allows eo:bands on assets only. Vantor puts the RGB band list
        # in the item properties; it describes the visual COG.
        assets["visual"].setdefault("eo:bands", props.pop("eo:bands"))
    if missing:
        props["odp:missing_assets"] = sorted(missing)
    for key, a in assets.items():
        desc = asset_description(key, a)
        if desc:
            a["description"] = desc
    if not any("data" in a["roles"] for a in assets.values()) and "visual" in assets:
        # Vantor items carry only the RGB visual COG. It is the primary data.
        assets["visual"]["roles"] = ["visual", "data"]
    upgrade_projection(props)
    exts = set(up.get("stac_extensions", []))
    if PROJ_V1 in exts:
        exts.discard(PROJ_V1)
        exts.add(PROJ_V2)
    if CLASS_V11 in exts:
        exts.discard(CLASS_V11)
        exts.add(CLASS_V2)
    text = json.dumps([props, assets])
    if '"raster:' not in text:
        exts.discard(RASTER_V11)
    if '"file:' in text:
        exts.add(FILE_SCHEMA)
    item = {
        "type": "Feature",
        "stac_version": "1.1.0",
        "stac_extensions": sorted(exts),
        "id": iid,
        "geometry": up["geometry"],
        "bbox": up["bbox"],
        "properties": props,
        "links": [
            {"rel": "root", "href": None, "type": JSON},
            {"rel": "parent", "href": "../collection.json", "type": JSON},
            {"rel": "collection", "href": "../collection.json", "type": JSON},
            {"rel": "derived_from", "href": href, "type": JSON, "title": "Upstream STAC item"},
        ],
        "assets": assets,
        "collection": slug,
    }
    return item


def event_date(raw: str) -> str:
    """RFC 3339 from the publisher's event date. Two Vantor events write
    `2026-04-24:T00.00.00Z` and `2026-07-06:00:00:00Z`; the date part is
    kept and a time is used only when it parses."""
    raw = raw.strip()
    try:
        return rfc3339(raw)
    except ValueError:
        pass
    m = re.match(r"^(\d{4}-\d{2}-\d{2})[^0-9]*(\d{2})[:.](\d{2})[:.](\d{2})Z?$", raw)
    if m:
        return rfc3339(f"{m.group(1)}T{m.group(2)}:{m.group(3)}:{m.group(4)}Z")
    m = re.match(r"^(\d{4}-\d{2}-\d{2})", raw)
    if m:
        return f"{m.group(1)}T00:00:00Z"
    raise SystemExit(f"cannot read the event date {raw!r}")


def union_bbox(boxes):
    xs0, ys0, xs1, ys1 = zip(*[(b[0], b[1], b[2], b[3]) for b in boxes])
    return [min(xs0), min(ys0), max(xs1), max(ys1)]


def write_json(path: Path, doc: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")


def write_items_parquet(items: list[dict], out: Path) -> None:
    import stac_geoparquet.arrow
    from geoparquet_io.api.table import Table

    table = stac_geoparquet.arrow.parse_stac_items_to_arrow(items).read_all()
    ordered = Table(table, geometry_column="geometry").sort_hilbert().to_arrow()
    ordered = ordered.replace_schema_metadata(table.schema.metadata)
    stac_geoparquet.arrow.to_parquet(ordered, out)


def md_link_list(rows):
    return "\n".join(f"- {r}" for r in rows)


def event_text(ev: dict, upstream: dict) -> str:
    """The upstream event description, or a plain statement when there is none."""
    desc = (upstream.get("description") or "").strip()
    if not desc or desc in (upstream.get("title", "").strip(), upstream["id"]):
        return (
            f"{PROGRAMS[ev['program']]['name']} imagery released for the event "
            f"`{ev['upstream_id']}`. The publisher gives no description of this event."
        )
    # Upstream text is untrusted: a code fence in it would become a block
    # that readers, and tests/test_doc_queries.py, take for ours.
    return desc.replace("`" * 3, "'" * 3)


def summarise(items: list[dict]) -> dict:
    dts = sorted((i["properties"]["datetime"] for i in items), key=utc)  # as times, not text
    platforms = collections.Counter(
        i["properties"].get("platform") or i["properties"].get("vehicle_name") or "unknown" for i in items
    )
    phases = collections.Counter(i["properties"].get("phase") for i in items if i["properties"].get("phase"))
    acquisitions = {i["properties"].get("catalog_id", i["id"]) for i in items}
    return {
        "n": len(items),
        "start": dts[0],
        "end": dts[-1],
        "platforms": platforms,
        "phases": phases,
        "acquisitions": len(acquisitions),
    }


def fmt_platforms(c: collections.Counter) -> str:
    return ", ".join(f"{k} ({v})" for k, v in sorted(c.items(), key=lambda kv: (-kv[1], kv[0])))


def collection_title(ev: dict) -> str:
    t = ev["title"]
    if str(ev["year"]) not in t:
        t = f"{t} {ev['year']}"
    return f"{t}, {PROGRAMS[ev['program']]['short']} Open Data"


def collection_dir(ev: dict) -> Path:
    safe_component(ev["slug"], "collection id")
    if ev["program"] == "vantor":
        return CATALOG / "vantor" / ev["slug"]
    return CATALOG / "maxar" / str(ev["year"]) / ev["slug"]


def collection_dir_for(upstream_id: str) -> Path:
    """The collection directory of an event in tools/events.yaml."""
    for ev in load_events():
        if ev["upstream_id"] == upstream_id:
            return collection_dir(ev)
    raise SystemExit(f"{upstream_id} is not in tools/events.yaml")


def version_assets(coll_dir: Path, staged: tuple[Path, str | None] | None = None) -> dict:
    """Archived item indexes: the ones collection.json already declares, plus
    the one archive tools/sync.py staged and verified in this run, given as
    (path, the publisher's edit time of that version). Any other file under
    versions/ is ignored: only a declared or verified archive is listed."""
    assets = {}
    path = coll_dir / "collection.json"
    previous = json.loads(path.read_text()) if path.exists() else {}
    for key, a in previous.get("assets", {}).items():
        if key.startswith("version-"):
            assets[key] = a
    if staged:
        archived, source = staged
        label = archived.stem[len("items-"):]
        key = f"version-{label}"
        if key in assets:
            raise SystemExit(f"{coll_dir.name}: {key} is already declared")
        assets[key] = {
            "href": f"./versions/{archived.name}",
            "type": PARQUET,
            "title": f"Item index, version of {label}",
            "description": f"items.parquet as extracted on {label}, kept unchanged when a later "
            "sync replaced it.",
            "roles": ["archive", "metadata"],
            "file:size": archived.stat().st_size,
            "file:checksum": multihash(archived),
        }
        if source:
            assets[key]["odp:source_updated"] = source
    return dict(sorted(assets.items()))


GROUP_LIMIT = 20  # PTL-CAT-001: fewer than this many entries under one object
GROUPS = "groups"  # the directory of a collection that holds its browsing catalogs


def group_keys(item: dict) -> list[tuple[str, str]]:
    """The levels an item can be grouped by, coarse to fine: acquisition
    date, acquisition, UTM zone, then each longer prefix of the quadkey."""
    p = item["properties"]
    keys = [("date", p["datetime"][:10]), ("acquisition", p.get("catalog_id") or item["id"])]
    if p.get("utm_zone") is not None:
        keys.append(("zone", str(p["utm_zone"])))
    q = str(p.get("quadkey") or "")
    keys += [("quadkey", q[:n]) for n in range(1, len(q) + 1)]
    return keys


GROUP_DIR = {"date": "{}", "acquisition": "{}", "zone": "z{}", "quadkey": "q{}"}


def group_dir(level: str, value) -> str:
    if isinstance(value, tuple):  # a range of values, first to last
        return "--".join(GROUP_DIR[level].format(v) for v in value)
    return GROUP_DIR[level].format(value)


def group_label(level: str, value, items: list[dict]) -> str:
    if isinstance(value, tuple):
        first, last = value
        return {"date": f"{first} to {last}", "acquisition": f"acquisitions {first} to {last}",
                "zone": f"UTM zones {first} to {last}"}.get(level, f"quadkeys {first} to {last}")
    if level == "date":
        return value
    if level == "acquisition":
        platform = items[0]["properties"].get("platform")
        return f"acquisition {value}" + (f" ({platform})" if platform else "")
    if level == "zone":
        return f"UTM zone {value}"
    return f"quadkey {value}"


def group_tree(items: list[dict], start: int = 0) -> list[dict] | None:
    """Browsing groups for a list of items, or None when the list is short.

    A list of GROUP_LIMIT or more items splits on the first level, from
    `start` on, that gives more than one group; each group splits again
    the same way. Levels that would not split are skipped, so no group has
    a single subgroup. A split into GROUP_LIMIT or more groups is bounded
    by ranges of consecutive values (bound_children), so no catalog lists
    GROUP_LIMIT or more entries.
    """
    if len(items) < GROUP_LIMIT:
        return None
    depth = min(len(group_keys(i)) for i in items)
    for j in range(start, depth):
        by: dict[str, list[dict]] = {}
        for i in items:
            by.setdefault(group_keys(i)[j][1], []).append(i)
        if len(by) > 1:
            level = group_keys(items[0])[j][0]
            order = sorted(by, key=lambda v: (int(v), v) if level == "zone" and v.isdigit() else (0, v))
            return bound_children([{"level": level, "value": v, "items": by[v], "groups": group_tree(by[v], j + 1)}
                                   for v in order])
    raise SystemExit(f"cannot group {len(items)} items below {GROUP_LIMIT}: they share every key")


def bound_children(groups: list[dict]) -> list[dict]:
    """Fold a list of GROUP_LIMIT or more sibling groups into ranges of
    consecutive ones, nesting ranges when one level of them is not enough."""
    if len(groups) < GROUP_LIMIT:
        return groups
    size = -(-len(groups) // (GROUP_LIMIT - 1))
    out = []
    for k in range(0, len(groups), size):
        chunk = groups[k:k + size]
        if len(chunk) == 1:
            out.append(chunk[0])
            continue
        out.append({"level": chunk[0]["level"], "value": (chunk[0]["value"], chunk[-1]["value"]),
                    "items": [i for g in chunk for i in g["items"]], "groups": bound_children(chunk)})
    return bound_children(out)


def item_link(i: dict, href: str) -> dict:
    return {
        "rel": "item",
        "href": href,
        "type": "application/geo+json",
        "title": f"{i['properties']['datetime'][:10]} {i['properties'].get('platform', '')} {i['id']}".replace("  ", " "),
    }


def overview_tags(path: Path) -> dict | None:
    """The tags tools/overviews.py writes into a mosaic: what went into it.
    None for a file without them (an older render), which is then left out."""
    import rasterio  # only a build with mosaics on disk needs it

    with rasterio.open(path) as ds:
        tags = ds.tags()
    want = ("ODP_SCENES", "ODP_ITEMS", "ODP_START", "ODP_END")
    return tags if all(k in tags for k in want) else None


def write_items(coll_dir: Path, coll_title: str, ev: dict, items: list[dict], groups: list[dict] | None,
                root_href: str) -> list[dict]:
    """Write the item JSON, under browsing catalogs when there are many, and
    return the collection's child or item links. Sets each item's root,
    parent and collection links in place, so items.parquet, written after
    this, holds the same records as the item JSON."""
    prog = PROGRAMS[ev["program"]]

    def place(item: dict, item_dir: Path, parent: str) -> None:
        depth = len(item_dir.relative_to(coll_dir).parts)
        item["links"][0]["href"] = "../" * depth + root_href
        item["links"][1]["href"] = parent
        item["links"][2]["href"] = "../" * depth + "collection.json"
        write_json(item_dir / f"{item['id']}.json", item)

    seen_ids: set[str] = set()
    if groups is None:
        for item in items:
            place(item, coll_dir / item["id"], "../collection.json")
        return [item_link(i, f"./{i['id']}/{i['id']}.json") for i in items]

    def write_group(g: dict, here: Path, chain: list[str], names: list[str], parent_href: str,
                    levels: list[tuple[str, str]]) -> dict:
        name = safe_component(group_dir(g["level"], g["value"]), "group directory")
        gdir = here / name
        chain = chain + [group_label(g["level"], g["value"], g["items"])]
        names = names + [name]
        levels = levels + [(g["level"], g["value"])]
        its = g["items"]
        dts = sorted((i["properties"]["datetime"] for i in its), key=utc)
        title = f"{coll_title}: {', '.join(chain)}"
        depth = len(gdir.relative_to(coll_dir).parts)
        if g["groups"] is None:
            for item in its:
                place(item, gdir / item["id"], "../catalog.json")
            children = [item_link(i, f"./{i['id']}/{i['id']}.json") for i in its]
        else:
            children = [write_group(sub, gdir, chain, names, "../catalog.json", levels) for sub in g["groups"]]
        span = dts[0][:10] if dts[0][:10] == dts[-1][:10] else f"{dts[0][:10]} to {dts[-1][:10]}"
        dated = any(level == "date" and not isinstance(v, tuple) for level, v in levels)
        description = (f"{plural(len(its), 'item')} of the {ev['upstream_id']} event: {', '.join(chain)}"
                       + ("" if dated else f", acquired {span}")
                       + ". A browsing group: the collection's items.parquet holds the same items.")
        cat = {
            "type": "Catalog",
            "stac_version": "1.1.0",
            "stac_extensions": [PORTOLAN_SCHEMA],
            "id": group_id(ev["slug"], names, seen_ids),
            "title": title,
            "description": description,
            "license": LICENSE,
            "keywords": NC_KEYWORDS,
            "odp:non_commercial": True,
            "links": [
                {"rel": "root", "href": "../" * depth + root_href, "type": JSON},
                {"rel": "parent", "href": parent_href, "type": JSON},
                {"rel": "describedby", "href": "./README.md", "type": MD, "title": "Group README"},
                {"rel": "agents", "href": "./AGENTS.md", "type": MD, "title": "Group agent guide"},
                {"rel": "license", "href": LICENSE_URL, "type": HTML, "title": "CC BY-NC 4.0 legal code"},
                *children,
            ],
        }
        write_json(gdir / "catalog.json", cat)
        up = "../" * depth
        where = group_filter(levels, its[0])
        listing = "\n".join(f"- [{c['title']}]({c['href']})" for c in children)
        (gdir / "README.md").write_text(
            f"# {title}\n\n{description}\n\n{listing}\n\n"
            f"License: CC BY-NC 4.0, non-commercial only; credit \"{prog['attribution']}\". "
            f"Source: the `{ev['upstream_id']}` event of the [{prog['name']}]({prog['root']}). "
            f"The [collection README]({up}README.md) describes the event.\n")
        (gdir / "AGENTS.md").write_text(
            f"# AGENTS.md: {title}\n\n{plural(len(its), 'item')}, {span}. These are the rows of the "
            f"collection's `items.parquet` where {where}: query that index instead of walking these "
            f"catalogs. The [collection guide]({up}AGENTS.md) has the queries and quirks. "
            "Licence: CC BY-NC 4.0, non-commercial.\n")
        return {"rel": "child", "href": f"./{name}/catalog.json", "type": JSON, "title": title}

    links = [write_group(g, coll_dir / GROUPS, [], [], "../../collection.json", []) for g in groups]
    for link in links:  # the top groups sit in GROUPS/, relative to the collection
        link["href"] = f"./{GROUPS}/{link['href'][2:]}"
    return links


def group_id(slug: str, names: list[str], seen: set[str]) -> str:
    """A browsing catalog's id: the slug and its directory names, joined.
    One longer than 128 characters keeps a readable head and ends with a
    digest of the whole path, so ids stay short and distinct."""
    full = "-".join([slug, *names]).lower()
    cid = full if len(full) <= 128 else f"{full[:111]}-{hashlib.sha256(full.encode()).hexdigest()[:16]}"
    cid = safe_component(cid, "group id")
    if cid in seen:
        raise SystemExit(f"duplicate browsing catalog id {cid}")
    seen.add(cid)
    return cid


def group_filter(levels: list[tuple[str, str]], item: dict) -> str:
    """The items.parquet filter a group stands for, in words."""
    out = []
    key = "catalog_id" if item["properties"].get("catalog_id") else "id"
    for level, value in levels:
        if isinstance(value, tuple):
            first, last = value
            out.append({"date": f"`datetime` falls from {first} to {last} (UTC dates)",
                        "acquisition": f"`{key}` is from `{first}` to `{last}`, sorted as text",
                        "zone": f"`utm_zone` is from {first} to {last}"}.get(
                            level, f"`quadkey` starts with a prefix from `{first}` to `{last}`"))
        elif level == "date":
            out.append(f"`datetime` falls on {value} (UTC)")
        elif level == "acquisition":
            out.append(f"`{key}` is `{value}`")
        elif level == "zone":
            out.append(f"`utm_zone` is {value}")
        else:
            out.append(f"`quadkey` starts with `{value}`")
    return ", ".join(out)


def build_collection(ev: dict, snap: Path, crawled_at: str, sizes: dict[str, int],
                     source_updated: str | None = None,
                     staged: tuple[Path, str | None] | None = None,
                     checksums: dict[str, str] | None = None) -> dict:
    program = ev["program"]
    prog = PROGRAMS[program]
    src = snap / program / ev["upstream_id"]
    upstream = json.loads((src / "collection.json").read_text())
    rows = [json.loads(line) for line in (src / "items.jsonl").read_text().splitlines() if line]
    if not rows:
        raise SystemExit(f"{ev['upstream_id']}: no items in snapshot")

    coll_dir = collection_dir(ev)
    depth = 2 if program == "vantor" else 3
    root_href = "../" * depth + "catalog.json"
    versions = version_assets(coll_dir, staged)

    # Clear stale generated item directories. Keep tracked files, the
    # thumbnail and archived versions.
    if coll_dir.exists():
        for child in coll_dir.iterdir():
            if child.is_dir() and child.name != "versions":
                shutil.rmtree(child)
    coll_dir.mkdir(parents=True, exist_ok=True)

    items = []
    seen = set()
    for row in rows:
        item = normalise_item(program, ev["slug"], row["href"], row["item"], sizes, checksums)
        if item["id"] in seen:
            raise SystemExit(f"{ev['upstream_id']}: duplicate item id {item['id']}")
        seen.add(item["id"])
        items.append(item)
    items.sort(key=lambda i: (utc(i["properties"]["datetime"]), i["id"]))
    # A collection holding a single COG exposes it as a collection-level asset
    # with no item directory (PORTO-CORE-017, PORTO-CORE-072, PTL-COL-001).
    # It has no items.parquet either: an item mirror needs item JSON to
    # mirror (PTL-COL-005).
    single = len(items) == 1
    parquet = coll_dir / "items.parquet"
    if single:
        parquet.unlink(missing_ok=True)
        item_links: list[dict] = []
    else:
        # Item links, or child links to the browsing catalogs that hold them.
        # Written first: placement sets the links the index records too.
        item_links = write_items(coll_dir, collection_title(ev), ev, items, group_tree(items), root_href)
        # Cheap correctness guard: one item JSON per upstream item, nothing else.
        written = sum(1 for p in coll_dir.rglob("*.json")
                      if p.name not in ("catalog.json", "collection.json")
                      and "versions" not in p.relative_to(coll_dir).parts)
        if written != len(rows):
            raise SystemExit(f"{ev['upstream_id']}: wrote {written} items for {len(rows)} upstream")
        write_items_parquet(items, parquet)

    s = summarise(items)
    bbox = union_bbox([i["bbox"] for i in items])
    upstream_coll = urljoin(prog["root"], f"{ev['upstream_id']}/collection.json")
    browser = "https://radiantearth.github.io/stac-browser/#/external/" + upstream_coll.split("://", 1)[1]

    if single:
        facts = (
            f"This collection holds one scene, captured on {s['start'][:10]} by "
            f"{', '.join(sorted(s['platforms']))}."
        )
    else:
        facts = (
            f"This collection holds {s['n']:,} STAC items from "
            f"{plural(s['acquisitions'], 'satellite acquisition')}, captured between {s['start'][:10]} and {s['end'][:10]} by "
            f"{fmt_platforms(s['platforms'])}."
        )
    if s["phases"] and single:
        facts += f" The publisher labels it `{next(iter(s['phases']))}`-event imagery."
    elif s["phases"]:
        facts += " The publisher labels " + " and ".join(
            f"{v} as `{k}`-event" for k, v in sorted(s["phases"].items())
        ) + " imagery."
    description = (
        f"{event_text(ev, upstream)}\n\n"
        f"{facts} The imagery is {prog['format']}, and it stays in the publisher's "
        f"`{prog['bucket']}` bucket on AWS Open Data. "
        + ("This collection links its one scene in place as a collection asset. " if single else
           "Each item here links it in place, and `items.parquet` indexes every footprint and date for DuckDB. ")
        + f"**Non-commercial use only**: the imagery is © {prog['copyright']} under "
        f"[CC BY-NC 4.0]({LICENSE_URL}). See [AGENTS.md](AGENTS.md) for queries."
    )

    thumb = coll_dir / "thumbnail.jpg"
    assets = {}
    if thumb.exists():
        assets["thumbnail"] = {
            "href": "./thumbnail.jpg",
            "type": "image/jpeg",
            "title": "Preview of one scene from this event",
            "description": "A 3:2 crop of one scene's visual COG, read from its overviews by tools/thumbnails.py.",
            "roles": ["thumbnail"],
            "file:size": thumb.stat().st_size,
            "file:checksum": multihash(thumb),
        }
    overview = coll_dir / "overview.tif"
    made = overview_tags(overview) if overview.exists() and not single else None
    if made:
        n_used, n_items = int(made["ODP_SCENES"]), int(made["ODP_ITEMS"])
        no_cog = sum(1 for i in items if "visual" not in i["assets"])
        why = []
        small = n_items - n_used - no_cog
        if no_cog:
            why.append(f"{no_cog:,} {'has' if no_cog == 1 else 'have'} no visual COG in the bucket")
        if small > 0:
            one = small == 1
            why.append(f"{small:,} {'covers' if one else 'cover'} too little of any mosaic pixel to show "
                       f"at its resolution, and {'is' if one else 'are'} in the items")
        which = (f"all {n_items:,} items" if n_used == n_items else
                 f"{n_used:,} of the {n_items:,} items (of the others, {'; '.join(why)})")
        assets["overview"] = {
            "href": "./overview.tif",
            "type": "image/tiff; application=geotiff; profile=cloud-optimized",
            "title": "Overview mosaic of this event's scenes",
            "description": f"An 8-bit RGB COG in EPSG:4326, at most 4,096 pixels on its long side, of the "
            f"visual COGs of {which}. tools/overviews.py made it from the upstream COGs' own overview "
            "levels (no full-resolution read). Scenes are painted oldest first, so where they overlap "
            "the newest acquisition shows. start/end_datetime span the scenes it holds.",
            "roles": ["visual", "overview"],
            "start_datetime": made["ODP_START"],
            "end_datetime": made["ODP_END"],
            "file:size": overview.stat().st_size,
            "file:checksum": multihash(overview),
        }
    if single:
        scene = items[0]
        for key, a in scene["assets"].items():
            if key == "thumbnail":
                continue
            # A display-ready COG renders itself and needs no style
            # (PORTO-CORE-067), so it carries the data role only.
            assets[key] = {
                **a,
                "roles": ["data"],
                "title": f"{a.get('title', key)}, scene {scene['id']} ({scene['properties']['datetime'][:10]})",
            }
    else:
        assets["items"] = {
            "href": "./items.parquet",
            "type": PARQUET,
            "title": f"Item index, stac-geoparquet ({plural(s['n'], 'row')}, one per item)",
            "description": "Every item of this collection as one GeoParquet row: footprint, datetime, "
            "properties and asset hrefs. Query it with DuckDB instead of fetching item JSON.",
            "roles": ["collection-mirror"],
            "file:size": parquet.stat().st_size,
            "file:checksum": multihash(parquet),
        }
    assets.update(versions)

    # A promoted scene asset keeps its fields (eo:bands, proj:*), so the
    # collection declares the item extensions those fields come from.
    promoted_exts = set()
    if single:
        text = json.dumps(assets)
        for ext in items[0]["stac_extensions"]:
            name = ext.split("stac-extensions.github.io/", 1)[-1].split("/", 1)[0]
            if f'"{name}:' in text:
                promoted_exts.add(ext)


    summaries = {
        "platform": sorted(s["platforms"]),
    }
    gsds = sorted({i["properties"].get("gsd") or i["properties"].get("pan_gsd") for i in items} - {None})
    if gsds:
        summaries["gsd"] = {"minimum": gsds[0], "maximum": gsds[-1]}
    if s["phases"]:
        summaries["phase"] = sorted(s["phases"])

    keywords = [
        ev["hazard"],
        "disaster response",
        "satellite imagery",
        "very high resolution",
        prog["name"],
        str(ev["year"]),
        *NC_KEYWORDS,
    ]
    coll = {
        "type": "Collection",
        "stac_version": "1.1.0",
        "stac_extensions": sorted({PORTOLAN_SCHEMA, FILE_SCHEMA, *promoted_exts}),
        "id": ev["slug"],
        "title": collection_title(ev),
        "description": description,
        "license": LICENSE,
        "keywords": keywords,
        "attribution": prog["attribution"],
        "providers": [prog["producer"], HOST],
        "odp:program": program,
        "odp:event_id": ev["upstream_id"],
        "odp:non_commercial": True,
        "odp:item_count": len(items),
        "extent": {
            "spatial": {"bbox": [bbox]},
            "temporal": {"interval": [[s["start"], s["end"]]]},
        },
        "updated": crawled_at,
        "summaries": summaries,
        "assets": assets,
        "links": [
            {"rel": "root", "href": root_href, "type": JSON},
            {"rel": "parent", "href": "../catalog.json", "type": JSON},
            {"rel": "describedby", "href": "./README.md", "type": MD, "title": "Collection README"},
            {"rel": "agents", "href": "./AGENTS.md", "type": MD, "title": "Collection agent guide"},
            {"rel": "license", "href": LICENSE_URL, "type": HTML, "title": "CC BY-NC 4.0 legal code"},
            {
                "rel": "license",
                "href": prog["license_txt"],
                "type": "text/plain",
                "title": f"Licence notice in {prog['bucket']}",
            },
            {"rel": "via", "href": browser, "type": HTML, "title": f"Upstream event in STAC Browser ({prog['name']})"},
            {"rel": "canonical", "href": upstream_coll, "type": JSON, "title": "Upstream STAC collection"},
        ],
    }
    coll["links"] += item_links
    if upstream.get("odp:event_date"):
        raw = upstream["odp:event_date"]
        coll["odp:event_date"] = event_date(raw)
        if coll["odp:event_date"] != raw:
            coll["odp:event_date_upstream"] = raw  # the publisher's text, kept verbatim
    if source_updated:
        # When the publisher last changed this event's STAC JSON, from the
        # bucket listing. `updated` is the time of the last sync.
        coll["odp:source_updated"] = source_updated
    write_json(coll_dir / "collection.json", coll)
    write_collection_docs(coll_dir, ev, coll, s, upstream, items, sizes)
    return entry(ev, coll, coll_dir)


def entry(ev: dict, coll: dict, coll_dir: Path) -> dict:
    """What the subcatalog tables need from one collection."""
    n = coll.get("odp:item_count") or sum(1 for link in coll["links"] if link["rel"] == "item") or 1
    start, end = coll["extent"]["temporal"]["interval"][0]
    return {"ev": ev, "coll": coll, "dir": coll_dir, "summary": {"n": n, "start": start, "end": end}}


def sample_query(coll_dir: Path) -> str:
    rel = coll_dir.relative_to(CATALOG).as_posix()
    return f"{PUBLIC_BASE}/{rel}/items.parquet"


def acquisitions(items: list[dict]) -> list[dict]:
    """One row per satellite acquisition: Maxar tiles share a catalog_id,
    a Vantor item is one acquisition."""
    groups: dict[str, list[dict]] = collections.defaultdict(list)
    for i in items:
        groups[i["properties"].get("catalog_id") or i["id"]].append(i)
    rows = []
    for acq, its in groups.items():
        p = its[0]["properties"]
        gsds = [g for i in its for g in [i["properties"].get("gsd") or i["properties"].get("pan_gsd")]
                if isinstance(g, (int, float))]
        rows.append({
            "id": acq,
            "time": min((i["properties"]["datetime"] for i in its), key=utc),
            "date": min((i["properties"]["datetime"] for i in its), key=utc)[:10],
            "platform": p.get("platform") or "unknown",
            "phase": p.get("phase"),
            "gsd": (min(gsds), max(gsds)) if gsds else None,
            "items": len(its),
        })
    return sorted(rows, key=lambda r: (utc(r["time"]), r["id"]))


ACQ_ROWS = 25


def plural(n: int, noun: str) -> str:
    return f"{n:,} {noun}{'' if n == 1 else 's'}"


def utc(ts: str) -> datetime:
    """An RFC 3339 timestamp as an aware datetime, for comparison."""
    t = datetime.fromisoformat(ts.replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


def event_quirks(ev: dict, coll: dict, acqs: list[dict], partial: list[str]) -> list[str]:
    """What is particular to one event, computed from its metadata."""
    quirks = []
    if partial:
        quirks.append("Check the asset key before you request it: " + ", ".join(f"`{k}`" for k in partial)
                      + " is missing from some items.")
    first, last = int(acqs[0]["date"][:4]), int(acqs[-1]["date"][:4])
    if last - first >= 2:
        quirks.append(f"Acquisitions span {first} to {last}: filter on "
                      "`datetime` to separate pre-event from post-event imagery.")
    if ev.get("year") and first > int(ev["year"]):
        quirks.append(f"Every acquisition is from {first} or later, after the event year "
                      f"{ev['year']}: this is the publisher's data, mirrored as is.")
    event_date = coll.get("odp:event_date")
    if event_date:
        early = [r for r in acqs if r["phase"] == "post" and utc(r["time"]) < utc(event_date)]
        if early:
            n = len(early)
            quirks.append(f"{plural(n, 'acquisition')} labelled `post` {'predates' if n == 1 else 'predate'} "
                          f"the publisher's event time ({event_date}), the first on {early[0]['date']}: "
                          "decide on `datetime`, not on `phase` alone.")
    if coll.get("odp:event_date_upstream"):
        quirks.append(f"The publisher wrote the event date as `{coll['odp:event_date_upstream']}`; "
                      f"`odp:event_date` holds it as `{coll['odp:event_date']}`.")
    return quirks


def example_point(geometry: dict) -> tuple[float, float]:
    """A point inside a footprint, holes and concave shapes included, at a
    precision that keeps it inside."""
    from shapely.geometry import Point, shape
    footprint = shape(geometry)
    pt = footprint.representative_point()
    x, y = round(pt.x, 6), round(pt.y, 6)
    if not footprint.intersects(Point(x, y)):
        raise ValueError("the example point is outside the footprint")
    return x, y


def write_collection_docs(coll_dir: Path, ev: dict, coll: dict, s: dict, upstream: dict, items: list[dict],
                          sizes: dict[str, int]) -> None:
    """The collection README and AGENTS.md: what is particular to this event.

    What every event of a program shares (item model, quirks, licence text)
    is stated once, in the program's AGENTS.md and the root README, and
    linked from here.
    """
    prog = PROGRAMS[ev["program"]]
    url = sample_query(coll_dir)
    single = coll.get("odp:item_count", 0) == 1
    depth = len(coll_dir.relative_to(CATALOG).parts)
    up = "../" * depth
    program_guide = f"{up}{ev['program']}/AGENTS.md"
    acqs = acquisitions(items)
    # The newest scene whose visual COG the bucket listing shows: an upstream
    # href can be broken (ghana-explosion22 has one that answers 404).
    listed = [i for i in items if "visual" in i["assets"] and unquote(i["assets"]["visual"]["href"]) in sizes]
    newest = (listed or items)[-1]
    has_phase = any(r["phase"] for r in acqs)

    # Assets: name only those not on every item, the rest by key.
    keys = collections.Counter(k for i in items for k in i["assets"])
    everywhere = sorted(k for k, v in keys.items() if v == len(items))
    partial = sorted((k for k, v in keys.items() if v < len(items)), key=lambda k: (-keys[k], k))
    asset_line = "Every item has " + ", ".join(f"`{k}`" for k in everywhere) + "."
    if partial:
        asset_line += " Not every item has " + ", ".join(
            f"`{k}` ({keys[k]:,} of {len(items):,})" for k in partial) + "."
    if single:
        asset_line = "The collection carries the scene's COG itself: " + ", ".join(
            f"`{k}` ({', '.join(a['roles'])})" for k, a in sorted(coll["assets"].items())) + "."

    def acq_table(rows):
        tiles = any(r["items"] > 1 for r in rows)  # Maxar: tiles per acquisition
        head = ["Acquisition", "Date", "Satellite", "GSD (m)"] + (["Phase"] if has_phase else []) + (["Items"] if tiles else [])
        out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
        for r in rows[:ACQ_ROWS]:
            lo, hi = r["gsd"] or (None, None)
            gsd = "" if lo is None else f"{lo:.2f}" if f"{lo:.2f}" == f"{hi:.2f}" else f"{lo:.2f}-{hi:.2f}"
            cells = [f"`{r['id']}`", r["date"], r["platform"], gsd] + ([r["phase"] or ""] if has_phase else [])
            out.append("| " + " | ".join(cells + ([f"{r['items']:,}"] if tiles else [])) + " |")
        if len(rows) > ACQ_ROWS:
            how = "group by `catalog_id`" if tiles else "one row each"
            more = len(rows) - ACQ_ROWS
            out.append(f"\n{plural(more, 'more acquisition')} "
                       f"{'is' if more == 1 else 'are'} in `items.parquet` ({how}).")
        return "\n".join(out)

    event_date = coll.get("odp:event_date")
    timing = ""
    if event_date:
        before = [r for r in acqs if utc(r["time"]) < utc(event_date)]
        timing = (f"The publisher dates the event {event_date[:10]}; {len(before)} of the "
                  f"{plural(len(acqs), 'acquisition')} {'predates' if len(before) == 1 else 'predate'} it.")
    overview_line = (" The collection asset `overview` mosaics the scenes into one small COG, "
                     "newest on top." if "overview" in coll["assets"] else "")
    # The description's first paragraph is the publisher's account; the
    # second opens with this collection's counts, then program-wide text that
    # the program README states once.
    story, rest = coll["description"].split("\n\n", 1)
    counts = rest.split(" The imagery is ", 1)[0]
    readme = f"""# {coll['title']}

{story}

{counts} {timing}

## Acquisitions

{acq_table(acqs)}

{asset_line}{overview_line}
{("[AGENTS.md](AGENTS.md) gives its href." if listed else "") if single else f"Every item is a row of [`items.parquet`]({url}); [AGENTS.md](AGENTS.md) has queries."}

## License and source

CC BY-NC 4.0, non-commercial only: credit "{prog['attribution']}"
([licence notice]({up}README.md#license-non-commercial-only)). Mirrored from the
`{ev['upstream_id']}` collection of the [{prog['name']}]({prog['root']}); the
[{prog['short']} guide]({up}{ev['program']}/AGENTS.md) describes the imagery and its quirks.
"""
    (coll_dir / "README.md").write_text(readme)

    # A point inside the newest item's footprint, so the example returns
    # rows. tests/test_doc_queries.py checks that it does.
    cx, cy = example_point(newest["geometry"])
    crs = sorted({c for i in items for c in [i["properties"].get("proj:code"),
                                              *(a.get("proj:code") for a in i["assets"].values())] if c})
    crs_line = (f"COG CRS: {', '.join(f'`{c}`' for c in crs)}." if crs else
                "The COGs declare no CRS in STAC; read it from the file.")
    if single:
        query_section = """One scene, carried as a collection asset: there is no `items.parquet`.

"""
    else:
        query_section = f"""```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('{url}')
WHERE ST_Intersects(geometry, ST_Point({cx}, {cy}))
ORDER BY datetime;
```

"""
    # Only a COG the bucket listing shows: the program guides reuse it.
    cog_line = (f"The newest listed scene's COG, to open as the program guide shows:\n"
                f"`{listed[-1]['assets']['visual']['href']}`\n") if listed else ""
    quirks = event_quirks(ev, coll, acqs, partial)
    gone = [i for i in items if i["properties"].get("odp:missing_assets")]
    if gone:
        keys = sorted({k for i in gone for k in i["properties"]["odp:missing_assets"]})
        quirks.append(f"{plural(len(gone), 'item')} name upstream assets the bucket does not hold "
                      f"({', '.join(f'`{k}`' for k in keys)}). Those hrefs answer 404, so the mirror "
                      "drops them and lists their keys in `odp:missing_assets`.")
    quirk_text = "".join(f"- {q}\n" for q in quirks) or "- None beyond the program's.\n"
    agents = f"""# AGENTS.md: {coll['title']}

{"One scene" if single else f"{s['n']:,} items from {plural(len(acqs), 'acquisition')}"}, {s['start'][:10]} to {s['end'][:10]}, upstream event `{ev['upstream_id']}`. {crs_line}
The item model, CRS rules and quirks shared by every {prog['short']} event are in
[the program guide]({program_guide}). Licence: CC BY-NC 4.0, non-commercial.

## Acquisitions

{acq_table(acqs)}

## Scenes over a point

{query_section}{cog_line}
## Particular to this event

{quirk_text}"""
    (coll_dir / "AGENTS.md").write_text(agents)


def group_catalog(path: Path, cid: str, title: str, description: str, root_href: str,
                  children: list[tuple[str, str]], readme: str, agents: str, updated: str) -> None:
    doc = {
        "type": "Catalog",
        "stac_version": "1.1.0",
        "stac_extensions": [PORTOLAN_SCHEMA],
        "id": cid,
        "title": title,
        "description": description,
        "license": LICENSE,
        "keywords": ["disaster response", "satellite imagery", *NC_KEYWORDS],
        "odp:non_commercial": True,
        "updated": updated,
        "links": [
            {"rel": "root", "href": root_href, "type": JSON},
            {"rel": "parent", "href": "../catalog.json", "type": JSON},
            {"rel": "license", "href": LICENSE_URL, "type": HTML, "title": "CC BY-NC 4.0 legal code"},
            {"rel": "describedby", "href": "./README.md", "type": MD, "title": "README"},
            {"rel": "agents", "href": "./AGENTS.md", "type": MD, "title": "Agent guide"},
            *[{"rel": "child", "href": h, "type": JSON, "title": t} for h, t in children],
        ],
    }
    write_json(path / "catalog.json", doc)
    (path / "README.md").write_text(readme)
    (path / "AGENTS.md").write_text(agents)


def toc(built: list[dict], base: Path) -> str:
    rows = ["| Event | Upstream id | Items | Acquired |", "|---|---|---|---|"]
    for b in built:
        rel = b["dir"].relative_to(base).as_posix()
        s = b["summary"]
        count = f"{s['n']:,}" if "items" in b["coll"]["assets"] else "none (one scene, a collection asset)"
        rows.append(
            f"| [{b['coll']['title']}](./{rel}/README.md) | `{b['ev']['upstream_id']}` | "
            f"{count} | {s['start'][:10]} to {s['end'][:10]} |"
        )
    return "\n".join(rows)


def year_span(entries: list[dict]) -> str:
    years = sorted({e["ev"]["year"] for e in entries})
    return str(years[0]) if len(years) == 1 else f"{years[0]} to {years[-1]}"


def newest(entries: list[dict]) -> str:
    return max(e["coll"]["updated"] for e in entries)


NEWEST_COG = re.compile(r"The newest listed scene's COG, to open as the program guide shows:\n`(https://[^`]+)`")


def newest_visual(built: list[dict]) -> str | None:
    """The newest collection's example COG href, read from its tracked
    AGENTS.md: a sync from a fresh checkout has no item JSON for the
    collections it did not rebuild. write_collection_docs chose it from the
    scenes the bucket listing shows."""
    for b in sorted(built, key=lambda b: b["summary"]["end"], reverse=True):
        guide = b["dir"] / "AGENTS.md"
        m = NEWEST_COG.search(guide.read_text()) if guide.exists() else None
        if m:
            return m.group(1)
    return None


def cog_example(href: str | None, comment: str) -> str:
    if href is None:
        return ""
    return ("## Read a COG\n\n"
            f"```python\nimport rasterio\nhref = \"{href}\"  # {comment}\n"
            "with rasterio.open(href) as src:\n"
            "    print(src.crs, src.shape, src.overviews(1))\n```\n\n")


def build_groups(built: list[dict]) -> None:
    vantor = [b for b in built if b["ev"]["program"] == "vantor"]
    maxar = [b for b in built if b["ev"]["program"] == "maxar"]
    vantor.sort(key=lambda b: b["summary"]["end"], reverse=True)
    nc = (
        "All imagery is licensed CC BY-NC 4.0: non-commercial use only, with credit "
        "to the copyright holder."
    )

    vdir = CATALOG / "vantor"
    vtitle = f"Vantor Open Data Program events, {year_span(vantor)}"
    vdesc = (
        f"The {len(vantor)} events the Vantor Open Data Program has released since the company "
        "changed its name from Maxar, each a collection of full-strip Cloud-Optimized GeoTIFFs "
        f"linked in place from `s3://vantor-opendata`. {nc} Imagery © Vantor."
    )
    group_catalog(
        vdir, "vantor-events", vtitle, vdesc, "../catalog.json",
        [(f"./{b['dir'].name}/collection.json", b["coll"]["title"]) for b in vantor],
        f"# {vtitle}\n\n{vdesc}\n\n## Events\n\n{toc(vantor, vdir)}\n\n"
        "## License\n\nCC BY-NC 4.0, non-commercial only. Credit: \"Imagery © Vantor, CC BY-NC 4.0\".\n\n"
        f"## Provenance\n\nCrawled from [{PROGRAMS['vantor']['root']}]({PROGRAMS['vantor']['root']}). "
        f"See the [repository]({REPO}) for the build.\n",
        f"# AGENTS.md: {vtitle}\n\nOne collection per event, newest first. Each collection with "
        "more than one scene has `items.parquet`, a stac-geoparquet index of its items; a "
        "one-scene event carries its COG as a collection asset. Every COG href points at "
        "`vantor-opendata.s3.amazonaws.com`.\n\nLicense: CC BY-NC 4.0, non-commercial only.\n\n"
        "## The item model, for every Vantor event\n\n"
        "- One item is one full acquisition strip. Its id is the upstream id.\n"
        "- `visual` is the only image: an RGB COG in EPSG:4326, with roles `visual` and `data` on "
        "an item, and role `data` where a one-scene event carries it as a collection asset. "
        "The publisher's band list, which it puts in the item properties, is moved to the asset's "
        "`eo:bands`.\n"
        "- `phase` (`pre` or `post`) is the publisher's label. `published` is when it released "
        "the scene.\n"
        "- `platform` is copied from the publisher's `vehicle_name`, so one query works across "
        "Vantor and Maxar.\n\n"
        + cog_example(newest_visual(vantor), "any `assets.visual.href`") +
        "## Quirks\n\n"
        "- A strip COG can be tens of GB. Read overviews or windows, never the whole file.\n"
        "- Collection ids are slugs of the upstream event ids; `odp:event_id` keeps the exact "
        "upstream id.\n"
        "- `odp:event_date` is the publisher's event date, normalised to RFC 3339; where the "
        "publisher's text was malformed it is kept in `odp:event_date_upstream`.\n\n"
        "## Events\n\n" + toc(vantor, vdir) + "\n",
        newest(vantor),
    )

    mdir = CATALOG / "maxar"
    by_year: dict[int, list[dict]] = collections.defaultdict(list)
    for b in maxar:
        by_year[b["ev"]["year"]].append(b)
    years = sorted(by_year, reverse=True)
    for year in years:
        ydir = mdir / str(year)
        evs = sorted(by_year[year], key=lambda b: b["coll"]["title"])
        ytitle = f"Maxar Open Data Program events, {year}"
        ydesc = (
            f"The {len(evs)} events of {year} in the legacy Maxar Open Data Program, as Maxar ARD "
            f"tiles linked in place from `s3://maxar-opendata`. {nc} Imagery © Maxar Intelligence."
        )
        group_catalog(
            ydir, f"maxar-events-{year}", ytitle, ydesc, "../../catalog.json",
            [(f"./{b['dir'].name}/collection.json", b["coll"]["title"]) for b in evs],
            f"# {ytitle}\n\n{ydesc}\n\n## Events\n\n{toc(evs, ydir)}\n\n## License\n\n"
            "CC BY-NC 4.0, non-commercial only. Credit: \"Imagery © Maxar Intelligence (now Vantor), "
            "CC BY-NC 4.0\".\n\n## Provenance\n\nCrawled from "
            f"[{PROGRAMS['maxar']['root']}]({PROGRAMS['maxar']['root']}). See the [repository]({REPO}).\n",
            f"# AGENTS.md: {ytitle}\n\nEvents are grouped by the year in the event name. Each "
            "collection has `items.parquet`. The item model and quirks of every Maxar event are in "
            "[the Maxar guide](../AGENTS.md).\n\nLicense: CC BY-NC 4.0, non-commercial only.\n\n"
            "## Events\n\n" + toc(evs, ydir) + "\n",
            newest(evs),
        )
    mtitle = f"Maxar Open Data Program events, {year_span(maxar)}"
    total = sum(b["summary"]["n"] for b in maxar)
    mdesc = (
        f"The {len(maxar)} events of the legacy Maxar Open Data Program, from before the company "
        f"became Vantor, grouped by event year. {total:,} Maxar ARD tiles, linked in place from "
        f"`s3://maxar-opendata`. {nc} Imagery © Maxar Intelligence."
    )
    group_catalog(
        mdir, "maxar-events", mtitle, mdesc, "../catalog.json",
        [(f"./{y}/catalog.json", f"Maxar Open Data Program events, {y}") for y in years],
        f"# {mtitle}\n\n{mdesc}\n\n## Events\n\n{toc(sorted(maxar, key=lambda b: (-b['ev']['year'], b['coll']['title'])), mdir)}\n\n"
        "## License\n\nCC BY-NC 4.0, non-commercial only. Credit: \"Imagery © Maxar Intelligence "
        "(now Vantor), CC BY-NC 4.0\".\n\n## Provenance\n\nCrawled from "
        f"[{PROGRAMS['maxar']['root']}]({PROGRAMS['maxar']['root']}). See the [repository]({REPO}).\n",
        f"# AGENTS.md: {mtitle}\n\nOne subcatalog per event year, one collection per event. "
        "License: CC BY-NC 4.0, non-commercial only.\n\n"
        "## The item model, for every Maxar event\n\n"
        "- One item is one Maxar ARD tile of one acquisition, cut to a quadkey grid per UTM zone. "
        "Item ids are `<catalog_id>-z<utm_zone>-<quadkey>`; upstream ids are "
        "`<utm_zone>/<quadkey>/<catalog_id>`. Group by `catalog_id` for one acquisition.\n"
        "- COGs are in the tile's UTM zone, given in `proj:code` (for example `EPSG:32630`), not "
        "EPSG:4326. Footprints in `geometry` are EPSG:4326.\n"
        "- Tiles usually carry `pan_analytic` and `ms_analytic` (role `data`), `visual`, and masks "
        "(role `metadata`): the vector masks are GeoPackage, the `*-raster` masks are COGs. None of "
        "them is guaranteed; each collection's AGENTS.md names the keys some of its items lack.\n"
        "- Upstream items have no pre/post `phase` label. Compare `datetime` with the event "
        "yourself; several events include imagery from years before.\n\n"
        + cog_example(newest_visual(maxar), "any raster asset: visual, pan_analytic, ms_analytic") +
        "## Quirks\n\n"
        "- Upstream writes `datetime` as `2021-05-07 19:02:56Z`; it is normalised to RFC 3339.\n"
        "- Collection ids are slugs of the upstream event ids (`Iceland-Volcano_Eruption-Dec-2023` "
        "is `iceland-volcano-eruption-dec-2023`); `odp:event_id` keeps the exact upstream id.\n"
        "- The upstream item is linked from each item with `rel: derived_from`.\n",
        newest(maxar),
    )


def upstream_events(snap: Path) -> dict[str, set[str]]:
    """Event ids each upstream root catalog lists, from the snapshot."""
    out = {}
    for program in PROGRAMS:
        path = snap / program / "catalog.json"
        if not path.exists():
            continue
        root = json.loads(path.read_text())
        out[program] = {
            link["href"].rstrip("/").split("/")[-2] for link in root["links"] if link["rel"] == "child"
        }
    return out


def load_events() -> list[dict]:
    return yaml.safe_load((ROOT / "tools" / "events.yaml").read_text())["events"]


def run(snapshot: Path, wanted: set[str] | None = None, built_list: Path | None = None) -> int:
    """Rebuild the wanted events (all in the snapshot when None), then the
    subcatalogs and the root's `updated`. Returns how many were rebuilt."""
    events = load_events()
    known = {ev["upstream_id"] for ev in events}
    if wanted and wanted - known:
        raise SystemExit(f"not in tools/events.yaml: {', '.join(sorted(wanted - known))}")

    for program, ids in upstream_events(snapshot).items():
        for new in sorted(ids - known):
            print(f"notice upstream {program} event {new} is not in tools/events.yaml; "
                  "tools/sync.py adds new events", flush=True)

    builder = Builder(snapshot)
    # Only what the last crawl fetched counts as current. An event directory
    # left over from an older crawl, or one upstream no longer links, keeps
    # its last build and its `updated`.
    crawl = json.loads((snapshot / "crawl.json").read_text())
    linked = set().union(*upstream_events(snapshot).values())
    fresh = set(crawl["events"]) if "events" in crawl else None
    rebuilt = 0
    built: list[str] = []
    for ev in events:
        if wanted is not None and ev["upstream_id"] not in wanted:
            continue
        current = ev["upstream_id"] in linked and (fresh is None or ev["upstream_id"] in fresh)
        if not current or not (snapshot / ev["program"] / ev["upstream_id"] / "items.jsonl").exists():
            if wanted is not None:
                raise SystemExit(f"{ev['upstream_id']}: not in the snapshot")
            print(f"notice {ev['upstream_id']} is not in the last crawl; keeping its last build", flush=True)
            continue
        b = builder.build(ev)
        built.append(b["dir"].relative_to(CATALOG).as_posix())
        rebuilt += 1
    finish(events)
    if built_list:
        built_list.write_text("".join(f"{d}\n" for d in built))
    return rebuilt


class Builder:
    """Builds single events from one snapshot, loading each listing once."""

    def __init__(self, snapshot: Path):
        self.snapshot = snapshot
        self.crawled_at = json.loads((snapshot / "crawl.json").read_text())["crawled_at"]
        self.sizes: dict[str, dict[str, int]] = {}
        self.source: dict[str, dict[str, str]] = {}
        self.checksums: dict[str, dict[str, str]] = {}

    def build(self, ev: dict, staged: tuple[Path, str | None] | None = None) -> dict:
        p = ev["program"]
        if p not in self.sizes:
            self.sizes[p] = load_sizes(self.snapshot, p)
            self.source[p] = load_source_updated(self.snapshot, p)
            self.checksums[p] = load_checksums(self.snapshot, p)
        b = build_collection(ev, self.snapshot, self.crawled_at, self.sizes[p],
                             self.source[p].get(ev["upstream_id"]), staged, self.checksums[p])
        print(f"ok  {p}/{ev['slug']}: {b['summary']['n']} items", flush=True)
        return b

    def add_checksums(self, program: str, new: dict[str, str]) -> None:
        """Checksums of objects hashed after the program was loaded."""
        self.checksums.setdefault(program, {}).update(new)


def finish(events: list[dict]) -> None:
    """Regenerate the subcatalogs and the root's `updated` from every
    collection.json on disk, rebuilt in this run or not."""
    entries = []
    for ev in events:
        path = collection_dir(ev) / "collection.json"
        if path.exists():
            entries.append(entry(ev, json.loads(path.read_text()), path.parent))
    build_groups(entries)
    root_path = CATALOG / "catalog.json"
    root = json.loads(root_path.read_text())
    root["updated"] = newest(entries)
    for link in root["links"]:
        if link["rel"] == "child":  # titles follow the generated subcatalogs
            link["title"] = json.loads((CATALOG / link["href"]).read_text())["title"]
    write_json(root_path, root)
    print(f"the catalog lists {len(entries)} collection(s)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--snapshot", required=True, type=Path)
    parser.add_argument("--events", help="comma-separated upstream event ids to rebuild (default: all in the snapshot)")
    parser.add_argument("--built-list", type=Path, help="write the collection directories built, for tools/gate.py")
    args = parser.parse_args()
    run(args.snapshot, set(args.events.split(",")) if args.events else None, args.built_list)
    return 0


if __name__ == "__main__":
    sys.exit(main())
