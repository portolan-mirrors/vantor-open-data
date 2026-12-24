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
    (cat / "g1" / "catalog.json").write_text(json.dumps(cat_doc(["./keep/collection.json", "./gone/collection.json"])))
    (cat / "g2" / "catalog.json").write_text(json.dumps(cat_doc(["./gone/collection.json"])))
    gates.prune(cat)
    root = json.loads((cat / "catalog.json").read_text())
    g1 = json.loads((cat / "g1" / "catalog.json").read_text())
    check("prune: missing child link dropped", [link["href"] for link in g1["links"] if link["rel"] == "child"] == ["./keep/collection.json"])
    check("prune: empty subcatalog removed", not (cat / "g2").exists())
    check("prune: root loses the link to it", [link["href"] for link in root["links"] if link["rel"] == "child"] == ["./g1/catalog.json"])

# --- publish phases ----------------------------------------------------------
from publish import Upload, phases  # noqa: E402

ups = [Upload(Path(p), p, "x") for p in [
    "catalog/catalog.json", "catalog/v/e/collection.json", "catalog/v/e/items.parquet",
    "catalog/v/e/versions/items-2026-12-24.parquet", "catalog/v/e/i/i.json", "catalog/v/e/README.md",
]]
order = [[u.key for u in ph] for ph in phases(ups)]
check("phases: archives first", order[0] == ["catalog/v/e/versions/items-2026-12-24.parquet"])
check("phases: data and items next", order[1] == ["catalog/v/e/items.parquet", "catalog/v/e/i/i.json"])
check("phases: collections and their guides before the catalogs above them",
      order[2] == ["catalog/v/e/collection.json", "catalog/v/e/README.md"])
check("phases: the root catalog last", order[3] == ["catalog/catalog.json"])
check("phases: nothing lost or repeated", sorted(k for g in order for k in g) == sorted(u.key for u in ups))

print()
if failures:
    raise SystemExit(f"{len(failures)} check(s) failed")
print("OK: tooling checks pass")
