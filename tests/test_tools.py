#!/usr/bin/env python3
"""Unit checks for the tooling's pure logic: no network, no bucket.

Covers the stac-node-validator batching, safe path components, the sync
plan (changed, new and removed events), year guessing for new events, gate
pruning, and the publish phase order.

Run: python3 tests/test_tools.py
"""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tests"))

failures = []


def check(name, cond):
    print(("ok    " if cond else "FAIL  ") + name)
    if not cond:
        failures.append(name)


# --- validator batching -------------------------------------------------------
from test_stac_valid import batches  # noqa: E402

paths = [f"p{i}" for i in range(4501)]
groups = batches(paths, 2000)
check("batches: sizes 2000, 2000, 501", [len(g) for g in groups] == [2000, 2000, 501])
check("batches: every path once, in order", [p for g in groups for p in g] == paths)
check("batches: empty input gives no batch", batches([], 2000) == [])
check("batches: exact multiple has no empty tail", [len(g) for g in batches(paths[:4000], 2000)] == [2000, 2000])

# --- safe ids ----------------------------------------------------------------
try:
    import build_catalog as build  # noqa: E402
except ImportError as exc:  # yaml missing: skip the rest loudly
    raise SystemExit(f"build dependencies missing ({exc}); pip install -r requirements.txt")


def refused(value):
    try:
        build.safe_component(value, "id")
    except SystemExit:
        return True
    return False


check("safe id: plain id accepted", not refused("10300100CB3D9F00-z17-031311102333"))
for bad in ["../x", "a/b", "", ".hidden", "a..b", "a\\b", "x" * 200]:
    check(f"safe id: {bad[:12]!r} refused", refused(bad))

# --- sync plan ---------------------------------------------------------------
import gate as gates  # noqa: E402
import sync  # noqa: E402

events = [{"upstream_id": "A"}, {"upstream_id": "B"}, {"upstream_id": "C"}]
current = {"vantor": {"A": {"digest": "1"}, "B": {"digest": "2x"}, "N": {"digest": "9"}}}
state = {"programs": {"vantor": {"A": {"digest": "1"}, "B": {"digest": "2"}, "C": {"digest": "3"}}}}
p = sync.plan(current, state, events, set())
check("plan: changed digest is changed", p["changed"] == ["B"])
check("plan: unknown event is new", p["new"] == [("vantor", "N")])
check("plan: vanished event is removed", p["removed"] == [("vantor", "C")])
check("plan: force rebuilds an unchanged event", sync.plan(current, state, events, {"A"})["changed"] == ["A", "B"])
check("plan: no state means everything changed",
      sync.plan(current, {"programs": {}}, events, set())["changed"] == ["A", "B"])

# --- year guess --------------------------------------------------------------
check("year: four digits", sync.guess_year("Bordeaux-France-Wildfire-July-2026", None, "2025-01-01T00:00:00Z") == 2026)
check("year: the event date beats the scenes", sync.guess_year("Some-Event", "2027-03-01", "2026-12-01T00:00:00Z") == 2027)
check("year: a day of month is not a year", sync.guess_year("Cyclone-Chido-Dec15", None, "2024-12-17T10:00:00Z") == 2024)
check("year: newest scene", sync.guess_year("Vanuatu-Earthquake-Dec17", None, "2024-12-19T00:00:00Z") == 2024)
check("year: two digits only without scenes", sync.guess_year("Brazil-Flooding-May24", None, None) == 2024)

# --- gate pruning ------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmp:
    cat = Path(tmp) / "catalog"

    def cat_doc(children):
        return {"type": "Catalog", "links": [{"rel": "root", "href": "x"}]
                + [{"rel": "child", "href": h} for h in children]}

    (cat / "g1" / "keep").mkdir(parents=True)
    (cat / "g1" / "keep" / "collection.json").write_text("{}")
    (cat / "g2").mkdir()
    (cat / "catalog.json").write_text(json.dumps(cat_doc(["./g1/catalog.json", "./g2/catalog.json"])))
    (cat / "g1" / "catalog.json").write_text(json.dumps(cat_doc(
        ["./keep/collection.json", "./gone/collection.json", "./typo/collection.json"])))
    (cat / "g2" / "catalog.json").write_text(json.dumps(cat_doc(["./gone/collection.json"])))
    gates.prune(cat, {"g1/gone", "g2/gone"})
    root = json.loads((cat / "catalog.json").read_text())
    g1 = json.loads((cat / "g1" / "catalog.json").read_text())
    kids = [link["href"] for link in g1["links"] if link["rel"] == "child"]
    check("prune: excluded child link dropped", "./gone/collection.json" not in kids)
    check("prune: an unexpected missing child stays for the link gate", "./typo/collection.json" in kids)
    check("prune: empty subcatalog removed", not (cat / "g2").exists())
    check("prune: root loses the link to it", [link["href"] for link in root["links"] if link["rel"] == "child"] == ["./g1/catalog.json"])

# --- archive decision ----------------------------------------------------------
import hashlib  # noqa: E402

with tempfile.TemporaryDirectory() as tmp:
    sync.CATALOG = Path(tmp) / "catalog"
    sync.ROOT = Path(tmp)
    coll_dir = sync.CATALOG / "vantor" / "ev"
    coll_dir.mkdir(parents=True)
    config = {"publish_dir": "catalog", "public_base": "https://example.invalid/m"}
    old_bytes = b"old index"
    old = {"updated": "2026-12-24T00:00:00Z", "odp:source_updated": "2026-12-01T00:00:00Z",
           "assets": {"items": {"href": "./items.parquet",
                                "file:checksum": "1220" + hashlib.sha256(old_bytes).hexdigest()}}}
    bucket: dict[str, bytes] = {}
    sync.exists = lambda url: url in bucket
    sync.fetch = lambda url: bucket.get(url)
    base = "https://example.invalid/m/vantor/ev/"

    bucket = {base + "items.parquet": old_bytes}
    out, data, already, _ = sync.outgoing(coll_dir, config, old)
    check("archive: label is the outgoing extract date", out.name == "items-2026-12-24.parquet")
    check("archive: the verified published bytes", data == old_bytes and not already)

    bucket = {base + "items.parquet": b"someone else"}
    try:
        sync.outgoing(coll_dir, config, old)
        check("archive: a changed published index stops the run", False)
    except sync.ArchiveConflict:
        check("archive: a changed published index stops the run", True)

    bucket = {base + "items.parquet": b"new index, half published",
              base + "versions/items-2026-12-24.parquet": old_bytes}
    out, data, already, _ = sync.outgoing(coll_dir, config, old)
    check("archive: a retry reuses the archive it already published", already and data == old_bytes)

    bucket = {base + "items.parquet": old_bytes, base + "versions/items-2026-12-24.parquet": b"other"}
    try:
        sync.outgoing(coll_dir, config, old)
        check("archive: other bytes under the label stop the run", False)
    except sync.ArchiveConflict:
        check("archive: other bytes under the label stop the run", True)

    old2 = json.loads(json.dumps(old))
    old2["assets"]["version-2026-12-24"] = {"href": "./versions/items-2026-12-24.parquet"}
    bucket = {base + "items.parquet": old_bytes}
    check("archive: a second version on one day gets -2",
          sync.outgoing(coll_dir, config, old2)[0].name == "items-2026-12-24-2.parquet")
    check("archive: no index, nothing to archive", sync.outgoing(coll_dir, config, {"assets": {}}) is None)

    # publish_list: only newly staged archives go out.
    (coll_dir / "versions").mkdir()
    (coll_dir / "versions" / "items-2026-01-01.parquet").write_bytes(b"older")
    (coll_dir / "versions" / "items-2026-12-24.parquet").write_bytes(old_bytes)
    (coll_dir / "collection.json").write_text("{}")
    (sync.CATALOG / "catalog.json").write_text("{}")
    listed = sync.publish_list([coll_dir], [coll_dir / "versions" / "items-2026-12-24.parquet"])
    check("publish list: the staged archive goes out", "vantor/ev/versions/items-2026-12-24.parquet" in listed)
    check("publish list: an older archive is never sent again", "vantor/ev/versions/items-2026-01-01.parquet" not in listed)
    check("publish list: collection and root documents go out",
          "vantor/ev/collection.json" in listed and "catalog.json" in listed)
    # A collection this run did not rebuild, with browsing catalogs left
    # from an older local build: none of them goes out.
    other = sync.CATALOG / "vantor" / "other"
    (other / "groups" / "2026-01-01").mkdir(parents=True)
    (other / "collection.json").write_text("{}")
    for name in ("catalog.json", "README.md", "AGENTS.md"):
        (other / "groups" / "2026-01-01" / name).write_text("{}")
    (coll_dir / "groups" / "2026-02-02").mkdir(parents=True)
    (coll_dir / "groups" / "2026-02-02" / "catalog.json").write_text("{}")
    listed = sync.publish_list([coll_dir], [])
    check("publish list: no browsing catalog of a collection the run did not rebuild",
          not any(p.startswith("vantor/other/") for p in listed))
    check("publish list: the rebuilt collection's browsing catalogs go out",
          "vantor/ev/groups/2026-02-02/catalog.json" in listed)

# --- publish phases ----------------------------------------------------------
from publish import Upload, phases  # noqa: E402

ups = [Upload(Path(p), p, "x") for p in [
    "catalog/catalog.json", "catalog/v/e/collection.json", "catalog/v/e/items.parquet",
    "catalog/v/e/versions/items-2026-12-24.parquet", "catalog/v/e/i/i.json", "catalog/v/e/README.md",
    "catalog/README.md",
]]
order = [[u.key for u in ph] for ph in phases(ups)]
check("phases: archives first", order[0] == ["catalog/v/e/versions/items-2026-12-24.parquet"])
check("phases: data and items next", order[1] == ["catalog/v/e/items.parquet", "catalog/v/e/i/i.json"])
check("phases: collections and their guides before the catalogs above them",
      order[2] == ["catalog/v/e/collection.json", "catalog/v/e/README.md"])
check("phases: root guides before the root catalog", order[3] == ["catalog/README.md"])
check("phases: the root catalog last, alone", order[-1] == ["catalog/catalog.json"])
deep = [Upload(Path("/x/versions/repo") / u.local, u.key, "x") for u in ups]
order_deep = [[u.key for u in ph] for ph in phases(deep, Path("/x/versions/repo/catalog"))]
check("phases: a 'versions' directory above the checkout changes nothing",
      order_deep[-1] == ["catalog/catalog.json"] and order_deep[0] == order[0])
check("phases: nothing lost or repeated", sorted(k for g in order for k in g) == sorted(u.key for u in ups))

print()
# --- doc-query guard ---------------------------------------------------------
import test_doc_queries as dq  # noqa: E402

doc = dq.CATALOG / "vantor" / "ev" / "AGENTS.md"
good = ("INSTALL spatial; LOAD spatial;\nSELECT id, datetime, platform, assets.visual.href AS cog\n"
        f"FROM read_parquet('{dq.PUBLIC}/vantor/ev/items.parquet')\n"
        "WHERE ST_Intersects(geometry, ST_Point(-76.5, 4.25))\nORDER BY datetime;\n")
check("doc queries: the generator's query over its own index runs", dq.generated_ok(doc, good))
check("doc queries: another collection's index does not", not dq.generated_ok(doc, good.replace("/ev/", "/other/")))
check("doc queries: anything added to it does not",
      not dq.generated_ok(doc, good.replace("ORDER BY datetime;", "ORDER BY datetime; COPY (SELECT 1) TO 'x';")))
check("doc queries: a stated row splits on the header's columns",
      dq.stated_rows("id  datetime                  sat\nA   2026-08-10 15:10:59.885Z  GE01\n")
      == [["A", "2026-08-10 15:10:59.885Z", "GE01"]])
check("doc queries: the same words in other columns do not match",
      dq.stated_rows("id  sat   phase\nA   GE01  post\n") != [["A", "GE01 post"]])

# --- example point -----------------------------------------------------------
from shapely.geometry import Point, shape  # noqa: E402
from build_catalog import example_point  # noqa: E402

u_shape = {"type": "Polygon", "coordinates": [[[0, 0], [3, 0], [3, 3], [2, 3], [2, 1], [1, 1], [1, 3], [0, 3], [0, 0]]]}
holed = {"type": "Polygon", "coordinates": [[[0, 0], [4, 0], [4, 4], [0, 4], [0, 0]],
                                            [[1, 1], [3, 1], [3, 3], [1, 3], [1, 1]]]}
for name, g in (("a concave", u_shape), ("a holed", holed)):
    check(f"example point: inside {name} footprint", shape(g).intersects(Point(*example_point(g))))

# --- program-guide COG example -------------------------------------------------
import tempfile  # noqa: E402
from build_catalog import newest_visual  # noqa: E402

with tempfile.TemporaryDirectory() as tmp:
    old, new = Path(tmp) / "old", Path(tmp) / "new"
    old.mkdir()
    new.mkdir()
    (old / "AGENTS.md").write_text("The newest listed scene's COG, to open as the program guide shows:\n`https://x/old.tif`\n")
    (new / "AGENTS.md").write_text("One scene, no example here.\n")
    built = [{"dir": old, "summary": {"end": "2025"}}, {"dir": new, "summary": {"end": "2026"}}]
    check("program COG example: read from tracked guides, no item JSON needed",
          newest_visual(built) == "https://x/old.tif")
    check("program COG example: none when no guide names one", newest_visual(built[1:]) is None)

# --- event quirks --------------------------------------------------------------
from build_catalog import event_quirks  # noqa: E402


def acq(date, phase=None, time=None):
    return {"date": date, "time": time or f"{date}T10:00:00Z", "phase": phase}


def has(quirks, text):
    return any(text in q for q in quirks)


ev = {"year": 2015}
check("quirks: imagery entirely after the event year is flagged",
      has(event_quirks(ev, {}, [acq("2023-10-25")], []), "after the event year"))
check("quirks: imagery starting in the event year is not",
      not has(event_quirks(ev, {}, [acq("2015-04-26"), acq("2016-01-01")], []), "after the event year"))
check("quirks: imagery spanning the event year is not",
      not has(event_quirks(ev, {}, [acq("2014-01-01"), acq("2017-01-01")], []), "after the event year"))
c = {"odp:event_date": "2026-08-10T12:34:28Z"}
day = [acq("2026-08-10", "post", "2026-08-10T10:00:00Z"), acq("2026-08-10", "post", "2026-08-10T12:34:28Z"),
       acq("2026-08-10", "post", "2026-08-10T15:00:00Z")]
q = event_quirks({}, c, day, [])
check("quirks: a post scene earlier on the event day is counted, alone and singular",
      has(q, "1 acquisition labelled `post` predates"))

# --- slug clashes --------------------------------------------------------------
from sync import slug_clash  # noqa: E402

drc = {"upstream_id": "DRC-Ebola-May-2026", "slug": "drc-ebola-may-2026"}
check("slug clash: an underscore twin of an existing event is refused",
      slug_clash({"upstream_id": "DRC_Ebola-May-2026", "slug": "drc-ebola-may-2026"}, [drc]) is not None)
check("slug clash: an unrelated new event proceeds",
      slug_clash({"upstream_id": "Peru-Flood-2027", "slug": "peru-flood-2027"}, [drc]) is None)
check("slug clash: two new events sharing a slug, the second is refused",
      slug_clash({"upstream_id": "X_Y", "slug": "x-y"}, [drc, {"upstream_id": "X-Y", "slug": "x-y"}]) is not None)

# --- browsing groups -------------------------------------------------------------
from build_catalog import GROUP_LIMIT, group_tree  # noqa: E402


def tile(date, acq, zone, quadkey):
    return {"id": f"{acq}-z{zone}-{quadkey}",
            "properties": {"datetime": f"{date}T10:00:00Z", "catalog_id": acq, "utm_zone": zone, "quadkey": quadkey}}


tiles = [tile("2024-05-11", "A1", 37, f"21{a}{b}{c}") for a in "0123" for b in "0123" for c in "0123"]  # 64
tiles += [tile("2024-05-12", "B1", 37, f"3{a}") for a in "0123"]  # 4


def nodes(groups):
    for g in groups:
        yield g
        if g["groups"]:
            yield from nodes(g["groups"])


tree = group_tree(tiles)
check("groups: a short list is not grouped", group_tree(tiles[:GROUP_LIMIT - 1]) is None)
check("groups: no group holds 20 or more items directly",
      all(len(g["items"]) < GROUP_LIMIT for g in nodes(tree) if g["groups"] is None))
check("groups: no group has a single subgroup", all(len(g["groups"]) > 1 for g in nodes(tree) if g["groups"]))
check("groups: every item lands in exactly one leaf",
      sorted(i["id"] for g in nodes(tree) if g["groups"] is None for i in g["items"]) == sorted(i["id"] for i in tiles))
check("groups: the first split is the acquisition date", [g["value"] for g in tree] == ["2024-05-11", "2024-05-12"])

# 400 dates, 2 tiles each: the dates need ranges, nested, to stay under the limit.
many = [tile(f"2024-{1 + d // 28:02d}-{1 + d % 28:02d}", f"A{d}", 37, f"2{k}") for d in range(400) for k in "01"]
mtree = group_tree(many)


def entries(groups):
    return [len(g["groups"]) if g["groups"] else len(g["items"]) for g in nodes(groups)]


check("groups: the collection lists fewer than 20 groups", len(mtree) < GROUP_LIMIT)
check("groups: no browsing catalog lists 20 or more entries", max(entries(mtree)) < GROUP_LIMIT)
check("groups: date ranges are first-to-last pairs",
      all(isinstance(g["value"], tuple) and g["value"][0] <= g["value"][1] for g in mtree))
check("groups: every item still lands in exactly one leaf",
      sorted(i["id"] for g in nodes(mtree) if g["groups"] is None for i in g["items"]) == sorted(i["id"] for i in many))
check("groups: no range holds a single group", all(len(g["groups"]) > 1 for g in nodes(mtree) if g["groups"]))
zones = [tile("2024-05-11", "A1", z, "0") for z in (9, 10, 11) for _ in range(7)]
check("groups: UTM zones sort as numbers", [g["value"] for g in group_tree(zones)] == ["9", "10", "11"])

# --- every collection has its stac-geoparquet index --------------------------------
# The tracked collection.json files are in every checkout, so this runs in CI.
# The one exception is the shape the spec requires of a collection holding a
# single COG (PORTO-CORE-017, PORTO-CORE-072): its COG at collection level,
# no item, and so no item mirror (PTL-COL-001, PTL-COL-005).
def one_cog(coll):
    cogs = [a for a in coll.get("assets", {}).values()
            if "data" in a.get("roles", []) and "cloud-optimized" in a.get("type", "")]
    return (len(cogs) == 1 and coll.get("odp:item_count", 1) == 1
            and not any(link["rel"] in ("item", "child") for link in coll["links"]))


lacking = []
for path in sorted((ROOT / "catalog").glob("**/collection.json")):
    coll = json.loads(path.read_text())
    asset = coll.get("assets", {}).get("items") or {}
    if one_cog(coll):
        continue
    if asset.get("href") != "./items.parquet" or asset.get("type") != "application/vnd.apache.parquet" \
            or "collection-mirror" not in asset.get("roles", []):
        lacking.append(path.parent.relative_to(ROOT / "catalog").as_posix())
check("every collection with items declares items.parquet as its stac-geoparquet index"
      + (f" (lacking: {', '.join(lacking)})" if lacking else ""),
      not lacking and any((ROOT / "catalog").glob("**/collection.json")))

# --- overview mosaics, offline -------------------------------------------------------
import numpy as np  # noqa: E402
import rasterio  # noqa: E402
from rasterio.enums import Resampling as R  # noqa: E402
from rasterio.transform import from_bounds  # noqa: E402

import overviews  # noqa: E402


def fixture_tif(path, bounds, bands, valid_until=None, ovr=True):
    """A 512-px square GeoTIFF of constant bands, EPSG:4326, with an internal
    mask that is valid west of `valid_until` (longitude), and internal
    overviews unless ovr is False."""
    n = 512
    data = np.array([np.full((n, n), v, np.uint8) for v in bands])
    mask = np.full((n, n), 255, np.uint8)
    if valid_until is not None:
        cut = int(round((valid_until - bounds[0]) / (bounds[2] - bounds[0]) * n))
        mask[:, cut:] = 0
        data[:, :, cut:] = 0
    with rasterio.Env(GDAL_TIFF_INTERNAL_MASK=True):
        with rasterio.open(path, "w", driver="GTiff", width=n, height=n, count=len(bands), dtype="uint8",
                           crs="EPSG:4326", transform=from_bounds(*bounds, n, n), tiled=True,
                           blockxsize=256, blockysize=256) as ds:
            ds.write(data)
            ds.write_mask(mask)
        if ovr:
            with rasterio.open(path, "r+") as ds:
                ds.build_overviews([2, 4, 8, 16], R.average)


with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    coll_dir = base / "ev"
    coll_dir.mkdir()
    fixture_tif(base / "red.tif", (0, 0, 1, 1), [200, 0, 0], valid_until=0.9)
    fixture_tif(base / "blue.tif", (0.6, 0, 1.6, 1), [0, 0, 200])
    fixture_tif(base / "pan.tif", (0, 0, 1, 1), [100])
    fixture_tif(base / "flat.tif", (0, 0, 1, 1), [1, 2, 3], ovr=False)
    items = [("a", "red.tif", "2024-01-01T00:00:00Z", [0, 0, 1, 1]),
             ("b", "blue.tif", "2024-02-01T00:00:00Z", [0.6, 0, 1.6, 1])]
    links = []
    for iid, tif, when, bbox in items:
        (coll_dir / iid).mkdir()
        (coll_dir / iid / f"{iid}.json").write_text(json.dumps({
            "id": iid, "bbox": bbox, "properties": {"datetime": when},
            "assets": {"visual": {"href": str(base / tif)}}, "links": []}))
        links.append({"rel": "item", "href": f"./{iid}/{iid}.json"})
    (coll_dir / "collection.json").write_text(json.dumps({
        "extent": {"spatial": {"bbox": [[0, 0, 1.95, 1]]}}, "links": links}))
    overviews.MAX_SIDE, overviews.CATALOG = 78, base  # 0.025 degrees a pixel
    out = overviews.build(coll_dir)
    with rasterio.open(out) as ds:
        px = lambda lon: [int(v) for v in ds.read(window=((20, 21), (int(lon / 0.025), int(lon / 0.025) + 1)))[:, 0, 0]]  # noqa: E731
        ok = lambda lon: bool(ds.dataset_mask()[20, int(lon / 0.025)])  # noqa: E731
        tags = ds.tags()
        check("overview: an 8-bit RGB tiled GeoTIFF in EPSG:4326", ds.count == 3 and ds.dtypes[0] == "uint8"
              and ds.crs.to_epsg() == 4326 and ds.profile.get("tiled"))
        red, blue = px(0.3), px(1.2)
        check("overview: the older scene shows where only it is valid", red[0] > 170 and red[2] < 30)
        check("overview: the newer scene paints over the older one where both are valid",
              px(0.75)[2] > 170 and px(0.75)[0] < 30)
        check("overview: the newer scene shows where only it is valid", ok(1.2) and blue[2] > 170)
        check("overview: no scene there, so masked", not ok(1.8))
        check("overview: tags record the scenes and their span",
              tags.get("ODP_SCENES") == "2" and tags.get("ODP_ITEMS") == "2"
              and tags.get("ODP_START") == "2024-01-01T00:00:00Z" and tags.get("ODP_END") == "2024-02-01T00:00:00Z")
    grid = from_bounds(0, 0, 1, 1, 40, 40)  # 0.025 degrees a pixel
    with rasterio.Env(**overviews.GDAL_ENV):
        w, rgb, valid = overviews.read_scene(str(base / "red.tif"), (0, 0, 1, 1), grid, 2800.0)
        edge = int(0.9 / 0.025) - 1  # the last mosaic column wholly west of the mask edge
        check("overview: a valid edge keeps its colour (masked samples not averaged in)",
              valid[20, edge] and int(rgb[0, 20, edge]) == 200)
        check("overview: masked columns are invalid", not valid[20, int(0.95 / 0.025)])
        _, prgb, _ = overviews.read_scene(str(base / "pan.tif"), (0, 0, 1, 1), grid, 2800.0)
        check("overview: a panchromatic scene becomes grey RGB", [int(prgb[b, 5, 5]) for b in range(3)] == [100] * 3)
        try:
            overviews.read_scene(str(base / "flat.tif"), (0, 0, 1, 1), grid, 2800.0)
            refused = False
        except RuntimeError as exc:
            refused = "no internal overviews" in str(exc)
        check("overview: a COG without internal overviews is refused, never read in full", refused)
        with rasterio.open(base / "red.tif") as src:
            check("overview: the coarsest overview no coarser than the mosaic pixel is chosen",
                  overviews.overview_level(src, 2800.0) == 2)  # factor 8: 1,740 m; factor 16: 3,480 m
    # A read that fails for any reason but a 404 fails the whole mosaic.
    (coll_dir / "b" / "b.json").write_text(json.dumps({
        "id": "b", "bbox": [0.6, 0, 1.6, 1], "properties": {"datetime": "2024-02-01T00:00:00Z"},
        "assets": {"visual": {"href": str(base / "absent.tif")}}, "links": []}))
    try:
        overviews.build(coll_dir)
        failed = False
    except RuntimeError:
        failed = True
    check("overview: a scene that cannot be read fails the mosaic", failed)
    overviews.MAX_SIDE = 4096

# --- sync detection sees asset-only changes ------------------------------------------
def digests_for(rows):
    with tempfile.TemporaryDirectory() as tmp:
        snap = Path(tmp)
        for program, root_url in sync.crawl.ROOTS.items():
            (snap / program).mkdir()
            (snap / program / "catalog.json").write_text(json.dumps(
                {"links": [{"rel": "child", "href": "./Ev-1/collection.json"}]}))
            base = root_url.rsplit("/", 1)[0]
            (snap / program / "sizes.tsv").write_text(
                "".join(f"{base}/Ev-1/{key}\t10\t{etag}\t{stamp}\n" for key, etag, stamp in rows))
        return sync.upstream_digests(snap, relist=False)["vantor"]["Ev-1"]


listing = [("collection.json", "e1", "2026-01-01T00:00:00.000Z"),
           ("a/a.json", "e2", "2026-01-02T00:00:00.000Z"),
           ("a/a-visual.tif", "e3", "2026-01-03T00:00:00.000Z")]
before_d = digests_for(listing)
after_d = digests_for(listing[:2] + [("a/a-visual.tif", "e4", "2026-03-01T00:00:00.000Z")])
gone_d = digests_for(listing[:2])
check("sync: a replaced COG (new ETag, same STAC JSON) changes the event digest",
      before_d["digest"] != after_d["digest"])
check("sync: a removed asset file changes the event digest", before_d["digest"] != gone_d["digest"])
check("sync: source_updated still reads the STAC JSON only",
      before_d["source_updated"] == after_d["source_updated"] == "2026-01-02T00:00:00Z")

# --- items.parquet holds the same links as the item JSON -----------------------------
# Runs on the build on disk (CI rebuilds before the gates); skipped without one.
import pyarrow.parquet as pq  # noqa: E402
from thumbnails import walk_items  # noqa: E402

compared, mismatched = 0, []
for path in sorted((ROOT / "catalog").glob("**/collection.json")):
    index = path.parent / "items.parquet"
    if not index.exists():
        continue
    try:
        on_disk = {i["id"]: i for i in walk_items(path, json.loads(path.read_text()))}
    except FileNotFoundError:
        continue  # a checkout with no build: nothing to compare
    rows = pq.read_table(index, columns=["id", "links"]).to_pylist()
    for row in rows:
        want = [(link["rel"], link["href"]) for link in on_disk.get(row["id"], {}).get("links", [])
                if link["rel"] in ("root", "parent", "collection")]
        got = [(link["rel"], link["href"]) for link in row["links"] if link["rel"] in ("root", "parent", "collection")]
        compared += 1
        if got != want:
            mismatched.append(f"{path.parent.name}/{row['id']}")
check(f"items.parquet: root, parent and collection links match the item JSON ({compared:,} rows)"
      + (f"; first mismatches: {', '.join(mismatched[:3])}" if mismatched else ""), not mismatched)

# --- review 264 and 266 regressions ----------------------------------------------------------
check("overview: an id holding 404 is not a missing object",
      not overviews.not_found(RuntimeError("https://x/105001004042BF00.tif: no internal overviews")))
check("overview: GDAL's HTTP 404 is a missing object",
      overviews.not_found(RuntimeError("HTTP response code: 404")))
check("overview: fractional and whole seconds order as times",
      overviews.when("2024-01-01T12:00:00Z") < overviews.when("2024-01-01T12:00:00.500000Z"))
from build_catalog import group_id, summarise  # noqa: E402

ids: set[str] = set()
deep = ["2025-11-01--2025-11-03", "1020010119AE3000--1040010119AE3000", "2025-11-02",
        "1020010119AE3000", "z18", "q0331132"]
long_a = group_id("hurricane-melissa-oct-2025", deep + ["q03311320"], ids)
long_b = group_id("hurricane-melissa-oct-2025", deep + ["q03311322"], ids)
check("groups: the fixture's ids are long enough to shorten",
      len("-".join(["hurricane-melissa-oct-2025", *deep, "q03311320"])) > 128)
check("groups: long ids stay at 128 characters and distinct", len(long_a) <= 128 and len(long_b) <= 128 and long_a != long_b)
try:
    group_id("hurricane-melissa-oct-2025", deep + ["q03311322"], ids)
    check("groups: a duplicate id stops the build", False)
except SystemExit:
    check("groups: a duplicate id stops the build", True)
frac = [{"id": "x", "properties": {"datetime": "2024-01-01T12:00:00.500000Z"}},
        {"id": "y", "properties": {"datetime": "2024-01-01T12:00:00Z"}}]
span = summarise(frac)
from build_catalog import acquisitions  # noqa: E402

check("acquisitions: ordered by first time, not by date and id",
      [r["id"] for r in acquisitions(frac)] == ["y", "x"])
check("summarise: start and end are ordered as times",
      span["start"] == "2024-01-01T12:00:00Z" and span["end"] == "2024-01-01T12:00:00.500000Z")
with tempfile.TemporaryDirectory() as tmp:
    outer = Path(tmp)
    (outer / "collection.json").write_text("{}")  # unrelated, above the catalog
    saved = sync.CATALOG
    sync.CATALOG = outer / "repo" / "catalog"
    (sync.CATALOG / "vantor" / "ev" / "groups" / "d").mkdir(parents=True)
    (sync.CATALOG / "catalog.json").write_text("{}")
    (sync.CATALOG / "vantor" / "catalog.json").write_text("{}")
    (sync.CATALOG / "vantor" / "ev" / "collection.json").write_text("{}")
    (sync.CATALOG / "vantor" / "ev" / "groups" / "d" / "catalog.json").write_text("{}")
    names = [p.relative_to(sync.CATALOG).as_posix() for p in sync.group_files()]
    sync.CATALOG = saved
check("publish list: a collection.json above the checkout changes nothing",
      names == ["catalog.json", "vantor/catalog.json"])

# --- the bucket writer lock and pending record ---------------------------------------
import io  # noqa: E402
from datetime import datetime as _dt, timedelta as _td, timezone as _tz  # noqa: E402

import bucket_lock  # noqa: E402


class FakeS3:
    """Conditional puts as S3 and the Source Cooperative gateway do them."""

    class Error(Exception):
        def __init__(self, code, status):
            self.response = {"Error": {"Code": code}, "ResponseMetadata": {"HTTPStatusCode": status}}

    def __init__(self):
        self.objects, self.n = {}, 0

    def get_object(self, Bucket, Key):
        if Key not in self.objects:
            raise self.Error("NoSuchKey", 404)
        body, etag = self.objects[Key]
        return {"Body": io.BytesIO(body), "ETag": etag}

    def put_object(self, Bucket, Key, Body, IfNoneMatch=None, IfMatch=None, ContentType=None):
        cur = self.objects.get(Key)
        if IfNoneMatch == "*" and cur is not None:
            raise self.Error("PreconditionFailed", 412)
        if IfMatch is not None and (cur is None or cur[1] != IfMatch):
            raise self.Error("PreconditionFailed", 412)
        # Content-based, as S3's ETag of a single-part PUT is.
        etag = f'"{hashlib.md5(Body).hexdigest()}"'
        self.objects[Key] = (Body, etag)
        return {"ETag": etag}


s3 = FakeS3()
clock = [_dt(2026, 12, 24, 12, tzinfo=_tz.utc)]
now = lambda: clock[0]  # noqa: E731
a = bucket_lock.acquire(s3, "b", "p", owner="ci", now=now)
check("lock: the first writer takes it", a.key == "p/.locks/publish.json")
try:
    bucket_lock.acquire(s3, "b", "p", owner="hand", now=now)
    check("lock: a second writer is refused while it is held", False)
except bucket_lock.LockHeld as exc:
    check("lock: a second writer is refused while it is held", "ci" in str(exc))
a = bucket_lock.renew(s3, "b", a, now=now)
check("lock: the holder renews it", json.loads(s3.objects[a.key][0])["owner"] == "ci")
clock[0] += _td(hours=5)
b = bucket_lock.acquire(s3, "b", "p", owner="hand", now=now)
check("lock: an expired lock is taken over", json.loads(s3.objects[b.key][0])["owner"] == "hand")
try:
    bucket_lock.renew(s3, "b", a, now=now)
    check("lock: the old holder's renewal fails once it was taken", False)
except bucket_lock.LockHeld:
    check("lock: the old holder's renewal fails once it was taken", True)
check("lock: the old holder cannot release another's lock", bucket_lock.release(s3, "b", a, now=now) is False)
check("lock: the holder releases it", bucket_lock.release(s3, "b", b, now=now))
c = bucket_lock.acquire(s3, "b", "p", owner="next", now=now)
check("lock: a released lock is taken at once", json.loads(s3.objects[c.key][0])["owner"] == "next")
check("pending: none at first", bucket_lock.read_pending(s3, "b", "p") == {"events": {}})
c, pend_etag = bucket_lock.write_pending(s3, "b", "p", c, {"events": {"Ev-1": {"indexes": ["1220aa"]}}})
check("pending: a failed run's record survives for the next run",
      bucket_lock.read_pending(s3, "b", "p")["events"]["Ev-1"]["indexes"] == ["1220aa"])
try:
    bucket_lock.write_pending(s3, "b", "p", a, {"events": {}}, expect=pend_etag)
    check("pending: only the lock holder writes it", False)
except bucket_lock.LockHeld:
    check("pending: only the lock holder writes it", True)
# A holder that renewed, then stalled past its lease, cannot replace the
# record a newer writer wrote meanwhile: the record's ETag moved on.
stale = c
c, newer_etag = bucket_lock.write_pending(s3, "b", "p", c, {"events": {"Ev-2": {"indexes": ["1220ff"]}}},
                                          expect=pend_etag)
stale_lock = bucket_lock.Handle(c.key, c.etag, c.token, c.owner)
try:
    renewed = []
    bucket_lock.write_pending(s3, "b", "p", stale_lock, {"events": {}}, expect=pend_etag, save=renewed.append)
    check("pending: a write over a newer record is refused", False)
except bucket_lock.LockHeld:
    check("pending: a write over a newer record is refused",
          bucket_lock.read_pending(s3, "b", "p")["events"] == {"Ev-2": {"indexes": ["1220ff"]}})
    c = renewed[-1]  # the refused write still renewed the lock: keep the live handle
try:
    bucket_lock.write_pending(s3, "b", "p", bucket_lock.Handle(c.key, "x", "t", "o"), {"events": {}}, expect=None)
    check("pending: a lost lock writes nothing", False)
except bucket_lock.LockHeld:
    check("pending: a lost lock writes nothing", True)
# Identical records still get distinct ETags (content-based ETags), so an
# old ETag can never match a newer record with the same events.
_h, e1 = bucket_lock.write_pending(s3, "b", "p", c, {"events": {"Ev-2": {"indexes": ["1220ff"]}}}, expect=newer_etag)
c = _h
_h, e2 = bucket_lock.write_pending(s3, "b", "p", c, {"events": {"Ev-2": {"indexes": ["1220ff"]}}}, expect=e1)
c = _h
check("pending: identical records get distinct ETags", e1 != e2 and e1 != newer_etag)
newer_etag = e2
check("pending: its events are rebuilt whatever upstream did",
      sync.pending_events({"events": {"Ev-1": {}, "Gone": {}}}, [{"upstream_id": "Ev-1"}]) == {"Ev-1"})
check("pending: an index a failed run left live is not another writer's",
      not sync.foreign_index("1220bb", "1220aa", "1220cc", ["1220bb"]))
check("pending: any other live index still is",
      sync.foreign_index("1220dd", "1220aa", "1220cc", ["1220bb"]))

# --- hashing multipart objects ---------------------------------------------------------
import hash_assets  # noqa: E402

with tempfile.TemporaryDirectory() as tmp:
    blob = Path(tmp) / "obj.tif"
    blob.write_bytes(b"x" * (3 << 20))
    want_sha = hashlib.sha256(blob.read_bytes()).hexdigest()
    check("hash: an object streams into SHA-256", hash_assets.stream_sha256(f"file://{blob}", 3 << 20) == want_sha)
    try:
        hash_assets.stream_sha256(f"file://{blob}", 5, sleep=lambda _s: None)
        check("hash: a short or long read is an error", False)
    except RuntimeError:
        check("hash: a short or long read is an error", True)
    saved_tables = hash_assets.TABLES
    hash_assets.TABLES = Path(tmp) / "tables"
    url = hash_assets.BUCKETS["maxar"] + "ev/a-visual.tif"
    hash_assets.write_table("maxar", {"ev/a-visual.tif": {"abc-2": (10, want_sha)}})
    check("hash: a row counts while the object keeps its ETag",
          hash_assets.checksums("maxar", {url: (10, "abc-2")}) == {url: "1220" + want_sha})
    check("hash: a replaced object (new ETag) has no checksum until hashed again",
          hash_assets.checksums("maxar", {url: (10, "def-2")}) == {})
    check("hash: a multipart ETag needs hashing, an MD5 one does not",
          hash_assets.needs_hash("abc-12") and not hash_assets.needs_hash("d41d8cd98f00b204e9800998ecf8427e"))
    hash_assets.TABLES = saved_tables

# --- review 272-274 regressions ------------------------------------------------------
import http.server  # noqa: E402
import threading as _threading  # noqa: E402
from types import SimpleNamespace  # noqa: E402

import publish as publish_mod  # noqa: E402


class _ETagHandler(http.server.BaseHTTPRequestHandler):
    body = b"y" * 1000

    def do_GET(self):  # noqa: N802
        if self.headers.get("If-Match") not in (None, '"good"'):
            self.send_response(412)
            self.end_headers()
            return
        self.send_response(200)
        self.send_header("ETag", '"good"')
        self.send_header("Content-Length", str(len(self.body)))
        self.end_headers()
        self.wfile.write(self.body)

    def log_message(self, *a):
        pass


server = http.server.HTTPServer(("127.0.0.1", 0), _ETagHandler)
_threading.Thread(target=server.serve_forever, daemon=True).start()
obj_url = f"http://127.0.0.1:{server.server_port}/obj.tif"
check("hash: a read bound to the listed ETag hashes that version",
      hash_assets.stream_sha256(obj_url, 1000, "good") == hashlib.sha256(_ETagHandler.body).hexdigest())
try:
    hash_assets.stream_sha256(obj_url, 1000, "old-2", sleep=lambda _s: None)
    check("hash: a replaced object is refused, never filed under the old ETag", False)
except hash_assets.ObjectChanged:
    check("hash: a replaced object is refused, never filed under the old ETag", True)
server.shutdown()

with tempfile.TemporaryDirectory() as tmp:
    saved_tables = hash_assets.TABLES
    hash_assets.TABLES = Path(tmp) / "tables"
    hash_assets.TABLES.mkdir()
    key, sha = "ev/b-visual.tif", "ab" * 32
    hash_assets.cache_path("maxar").write_text(f"{key}\tbeef-3\t7\t{sha}\n")
    url = hash_assets.BUCKETS["maxar"] + key
    check("hash: a cached, unpromoted row already counts for the build",
          hash_assets.checksums("maxar", {url: (7, "beef-3")}) == {url: "1220" + sha})
    check("hash: the tracked table is untouched until promotion",
          not (hash_assets.TABLES / "maxar.tsv").exists())
    check("hash: promotion moves the cache into the tracked table",
          hash_assets.promote() == 1 and (hash_assets.TABLES / "maxar.tsv").read_text().startswith(key)
          and not hash_assets.cache_path("maxar").exists())
    # A dry run caches a replacement version; upstream reverts; another
    # event publishes. The tracked version keeps its row, and is not hidden.
    hash_assets.cache_path("maxar").write_text(f"{key}\tnewer-3\t7\t{'cd' * 32}\n")
    check("hash: a cached replacement does not hide the listed version's row",
          hash_assets.checksums("maxar", {url: (7, "beef-3")}) == {url: "1220" + sha})
    other = hash_assets.BUCKETS["maxar"] + "ev/z.tif"
    check("hash: promotion moves only the versions the published metadata uses",
          hash_assets.promote({other: "x-2"}) == 0 and hash_assets.cache_path("maxar").exists()
          and "beef-3" in (hash_assets.TABLES / "maxar.tsv").read_text())
    check("hash: a promoted version replaces its key's tracked row",
          hash_assets.promote({url: "newer-3"}) == 1
          and "newer-3" in (hash_assets.TABLES / "maxar.tsv").read_text()
          and "beef-3" not in (hash_assets.TABLES / "maxar.tsv").read_text())
    hash_assets.cache_path("maxar").write_text(f"{key}\tolder-3\t7\t{'ef' * 32}\n")
    hash_assets.promote()
    check("hash: unfiltered promotion keeps the tracked versions beside the cached ones",
          "newer-3" in (hash_assets.TABLES / "maxar.tsv").read_text()
          and "older-3" in (hash_assets.TABLES / "maxar.tsv").read_text())
    check("hash: keys are taken as given, not decoded twice",
          hash_assets.key_of(hash_assets.BUCKETS["maxar"] + "ev/a%20b.tif") == "ev/a%20b.tif")
    # The builder picks up rows hashed after its first build of the program.
    snap = Path(tmp) / "snap"
    (snap / "maxar").mkdir(parents=True)
    (snap / "crawl.json").write_text(json.dumps({"crawled_at": "2026-12-24T00:00:00Z"}))
    new_key = "ev/c-visual.tif"
    (snap / "maxar" / "sizes.tsv").write_text(f"{hash_assets.BUCKETS['maxar']}{new_key}\t9\tcafe-2\t2026-01-01T00:00:00.000Z\n")
    builder = build.Builder(snap)
    builder.sizes["maxar"] = build.load_sizes(snap, "maxar")
    builder.checksums["maxar"] = build.load_checksums(snap, "maxar")
    before_refresh = dict(builder.checksums["maxar"])
    new_url = hash_assets.BUCKETS["maxar"] + new_key
    builder.add_checksums("maxar", {new_url: "1220" + sha})
    check("build: a checksum hashed mid-sync reaches the same sync's rebuild",
          new_url not in before_refresh and builder.checksums["maxar"].get(new_url) == "1220" + sha)
    try:
        hash_assets.listing_of(Path(tmp) / "nowhere", {"maxar"})
        check("hash: a missing listing for a requested program is an error", False)
    except SystemExit:
        check("hash: a missing listing for a requested program is an error", True)
    hash_assets.TABLES = saved_tables

# Two writers: one leaves pending uploads after the other read the record.
s3b = FakeS3()
with tempfile.TemporaryDirectory() as tmp:
    lock_file = Path(tmp) / "lock.json"
    first = bucket_lock.acquire(s3b, "b", "p", owner="first")
    bucket_lock.write_pending(s3b, "b", "p", first, {"events": {"Ev-9": {"indexes": ["1220ee"]}}})[0]
    bucket_lock.release(s3b, "b", first)
    second = bucket_lock.acquire(s3b, "b", "p", owner="second")
    second.save(lock_file)
    summ = {"failed": [], "notices": []}
    sync.publish_locked(SimpleNamespace(pending={"events": {}}), None, None, b"", "", [], set(), {}, summ,
                        s3b, "b", "p", lock_file)
    check("pending: a record that changed since the run read it stops the upload",
          summ["failed"] == ["pending-changed"]
          and bucket_lock.read_pending(s3b, "b", "p")["events"] == {"Ev-9": {"indexes": ["1220ee"]}})

# A lost lock stops the uploads that have not started.
s3c = FakeS3()
held = bucket_lock.acquire(s3c, "b", "p", owner="slow")
heart = publish_mod.Heartbeat(s3c, "b", held, None)
s3c.objects[held.key] = (b"{}", '"taken"')  # another writer took the expired lock
try:
    heart.beat()
except bucket_lock.LockHeld:
    pass


class CountingSession:
    def __init__(self):
        self.uploads = []

    def client(self, *_a, **_k):
        return SimpleNamespace(upload_file=lambda local, bucket, key, **kw: self.uploads.append(key))


check("lock: a lost lock is noticed at the next renewal", heart.lost.is_set())
counting = CountingSession()
up = [SimpleNamespace(key="k", local=Path("x"), content_type="x")]
check("lock: after it, no upload starts",
      publish_mod.upload_all(counting, "b", up, should_stop=heart.lost.is_set) == ["k"] and counting.uploads == [])
check("lock: while it is held, uploads go",
      publish_mod.upload_all(counting, "b", up, should_stop=lambda: False) == [] and counting.uploads == ["k"])

# By hand, the root goes out only when the published one is not newer.
with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    (base / "catalog.json").write_text(json.dumps({"updated": "2026-12-24T10:00:00Z"}))
    root_up = [SimpleNamespace(local=base / "catalog.json", key="p/catalog.json")]
    s3d = FakeS3()
    check("manual root: the first publication may go", publish_mod.root_refusal(s3d, "b", "p", root_up, base) is None)
    s3d.objects["p/catalog.json"] = (json.dumps({"updated": "2026-12-24T11:00:00Z"}).encode(), '"r"')
    check("manual root: a newer published root is not overwritten",
          "newer" in (publish_mod.root_refusal(s3d, "b", "p", root_up, base) or ""))
    check("manual root: a narrowed publish without the root is not affected",
          publish_mod.root_refusal(s3d, "b", "p", [], base) is None)

if failures:
    raise SystemExit(f"{len(failures)} check(s) failed")
print("OK: tooling checks pass")
