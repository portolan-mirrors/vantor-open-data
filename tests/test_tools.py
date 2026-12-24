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

# --- every collection has its stac-geoparquet index --------------------------------
# The tracked collection.json files are in every checkout, so this runs in CI.
# The one exception is the shape the spec requires of a collection holding a
# single COG (PORTO-CORE-017, PORTO-CORE-072): its COG at collection level,
# no item, and so no item mirror (PTL-COL-001, PTL-COL-005).
def one_cog(coll):
    cogs = [a for a in coll.get("assets", {}).values()
            if "data" in a.get("roles", []) and "cloud-optimized" in a.get("type", "")]
    return (len(cogs) == 1 and coll.get("odp:item_count") == 1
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

if failures:
    raise SystemExit(f"{len(failures)} check(s) failed")
print("OK: tooling checks pass")
