#!/usr/bin/env python3
"""Build one small overview mosaic COG per event from the upstream COGs' own
overview levels.

For each collection with more than one scene, every item's `visual` COG is
opened at the coarsest internal overview level that is still at least as
fine as the mosaic's pixel, so no full-resolution pixel is ever read. The
scenes are reprojected to EPSG:4326 and painted oldest first, so where they
overlap the newest acquisition shows. The result, `overview.tif` beside the
collection.json, is an 8-bit RGB JPEG COG with an internal mask, at most
MAX_SIDE pixels on its long side. tools/build_catalog.py lists it as the
collection asset `overview` (roles visual and overview) when it exists.

Run after a build, before the build that records checksums:

    env -u AWS_PROFILE python tools/overviews.py              # missing ones only
    env -u AWS_PROFILE python tools/overviews.py --only a,b   # these collections, redone
    env -u AWS_PROFILE python tools/overviews.py --force      # all, redone
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import re
from datetime import datetime
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import rasterio
import rasterio.shutil
from rasterio.enums import Resampling
from rasterio.transform import from_origin
from rasterio.warp import reproject
from rasterio.windows import Window

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thumbnails import CATALOG, GDAL_ENV, walk_items  # noqa: E402

MAX_SIDE = 4096  # tests set it smaller
HTTP_404 = re.compile(r"HTTP response code: 404\b")  # GDAL's wording; an id can hold "404"


def not_found(exc: Exception) -> bool:
    """Whether a read failed because the bucket has no such object."""
    return bool(HTTP_404.search(str(exc)))


def when(stamp: str) -> datetime:
    """An RFC 3339 time as a UTC datetime: strings with and without
    fractional seconds do not compare correctly as text."""
    return datetime.fromisoformat(stamp.replace("Z", "+00:00"))
WORKERS = 16
NAME = "overview.tif"


def overview_level(src, target_m: float) -> int | None:
    """The index of the coarsest overview whose pixel is no coarser than
    target_m metres, or None for full resolution (only when the COG has
    no overview fine enough, see read_scene)."""
    res = abs(src.transform.a)
    if src.crs and src.crs.is_geographic:
        res *= 111_320 * math.cos(math.radians((src.bounds.top + src.bounds.bottom) / 2))
    best = None
    for i, factor in enumerate(src.overviews(1)):
        if res * factor <= target_m:
            best = i
    return best


def read_scene(href: str, bounds, transform, target_m: float):
    """The scene reprojected onto the mosaic's grid, within its own bounds:
    (window, rgb, valid), or None when it holds no valid pixel there.

    Colour and validity are resampled together (premultiplied), so masked
    padding never darkens the edge of the valid image.
    """
    with rasterio.open(href) as probe:
        level = overview_level(probe, target_m)
        if level is None and probe.overviews(1):
            level = 0  # the finest overview: still no full-resolution read
        if level is None:
            raise RuntimeError(f"{href}: no internal overviews; refusing a full-resolution read")
    x0, y0, x1, y1 = bounds
    res = transform.a
    col0 = max(0, math.floor((x0 - transform.c) / res))
    row0 = max(0, math.floor((transform.f - y1) / res))
    col1 = math.ceil((x1 - transform.c) / res)
    row1 = math.ceil((transform.f - y0) / res)
    if col1 <= col0 or row1 <= row0:
        return None
    window = Window(col0, row0, col1 - col0, row1 - row0)
    dst_transform = rasterio.windows.transform(window, transform)
    with rasterio.open(href, overview_level=level) as src:
        data = src.read()
        weight = (src.dataset_mask() > 0).astype(np.float32)
        if data.shape[0] == 1:  # WorldView-1 is panchromatic
            data = np.repeat(data, 3, axis=0)
        shape = (window.height, window.width)
        common = dict(src_transform=src.transform, src_crs=src.crs, dst_transform=dst_transform,
                      dst_crs="EPSG:4326", resampling=Resampling.average)
        cover = np.zeros(shape, dtype=np.float32)
        reproject(weight, cover, **common)
        rgb = np.zeros((3,) + shape, dtype=np.uint8)
        valid = cover >= 0.5
        for b in range(3):
            num = np.zeros(shape, dtype=np.float32)
            reproject(data[b].astype(np.float32) * weight, num, **common)
            rgb[b][valid] = np.clip(np.rint(num[valid] / cover[valid]), 0, 255).astype(np.uint8)
    if not valid.any():
        return None
    return window, rgb, valid


def build(coll_dir: Path) -> Path | None:
    """Render the collection's mosaic. None for a one-scene collection.

    A scene whose read fails is retried once. A scene whose COG the bucket
    does not hold (HTTP 404) is left out and counted; any other failure
    fails the mosaic, so the caller can try again later. The COG records
    what went in as tags (ODP_SCENES, ODP_ITEMS, ODP_START, ODP_END), and
    the build reads them for the asset's description and datetimes.
    """
    coll = json.loads((coll_dir / "collection.json").read_text())
    items = sorted(walk_items(coll_dir / "collection.json", coll),
                   key=lambda i: (when(i["properties"]["datetime"]), i["id"]))
    scenes = [(i["bbox"], i["assets"]["visual"]["href"], i["properties"]["datetime"])
              for i in items if "visual" in i["assets"]]
    if len(items) < 2:
        return None
    if not scenes:
        raise RuntimeError(f"{coll_dir.name}: no item has a visual COG")
    x0, y0, x1, y1 = coll["extent"]["spatial"]["bbox"][0][:4]
    res = max(x1 - x0, y1 - y0) / MAX_SIDE
    width, height = max(1, math.ceil((x1 - x0) / res)), max(1, math.ceil((y1 - y0) / res))
    transform = from_origin(x0, y1, res, res)
    target_m = res * 111_320 * math.cos(math.radians((y0 + y1) / 2))
    rgb = np.zeros((3, height, width), dtype=np.uint8)
    mask = np.zeros((height, width), dtype=bool)
    used: list[str] = []
    unavailable = 0

    def read(box, href):
        flat = box[:4] if len(box) == 4 else [box[0], box[1], box[3], box[4]]
        for attempt in (1, 2):
            try:
                return read_scene(href, flat, transform, target_m)
            except Exception as exc:  # noqa: BLE001 - classified below
                if not_found(exc) or attempt == 2:
                    raise
        return None

    with rasterio.Env(**GDAL_ENV), ThreadPoolExecutor(WORKERS) as pool:
        # A bounded window of reads, consumed in datetime order so the newest
        # scene paints last; only WORKERS * 2 results are held at once.
        pending: collections.deque = collections.deque()
        todo = iter(scenes)
        while True:
            while len(pending) < WORKERS * 2:
                nxt = next(todo, None)
                if nxt is None:
                    break
                box, href, stamp = nxt
                pending.append((pool.submit(read, box, href), href, stamp))
            if not pending:
                break
            future, href, stamp = pending.popleft()
            try:
                got = future.result()
            except Exception as exc:  # noqa: BLE001
                if not_found(exc):
                    unavailable += 1
                    print(f"  skip  {href}: not in the bucket (404)", file=sys.stderr)
                    continue
                raise RuntimeError(f"{href}: {str(exc).splitlines()[0]}") from None
            if got is None:
                continue
            w, data, valid = got
            r0, c0 = w.row_off, w.col_off
            h, wd = min(w.height, height - r0), min(w.width, width - c0)
            sub = valid[:h, :wd]
            for b in range(3):
                rgb[b, r0:r0 + h, c0:c0 + wd][sub] = data[b, :h, :wd][sub]
            mask[r0:r0 + h, c0:c0 + wd] |= sub
            used.append(stamp)
            del got, data, valid
    if not used or not mask.any():
        raise RuntimeError(f"{coll_dir.name}: no scene gave a valid pixel; not writing an empty mosaic")
    out = coll_dir / NAME
    tmp = coll_dir / f".{NAME}.tmp.tif"  # a dotfile: publish.py never sends it
    profile = dict(driver="GTiff", width=width, height=height, count=3, dtype="uint8",
                   crs="EPSG:4326", transform=transform, photometric="RGB")
    tags = {"ODP_SCENES": str(len(used)), "ODP_ITEMS": str(len(items)),
            "ODP_START": min(used, key=when), "ODP_END": max(used, key=when)}
    with rasterio.Env(GDAL_TIFF_INTERNAL_MASK=True):
        with rasterio.MemoryFile() as mem:
            with mem.open(**profile) as ds:
                ds.write(rgb)
                ds.write_mask(mask.astype(np.uint8) * 255)
                ds.update_tags(**tags)
            with mem.open() as ds:
                rasterio.shutil.copy(ds, tmp, driver="COG", COMPRESS="JPEG", QUALITY=85,
                                     OVERVIEW_RESAMPLING="AVERAGE", BLOCKSIZE=512)
    tmp.replace(out)
    print(f"ok    {coll_dir.relative_to(CATALOG)}: {width}x{height}, {len(used)} of {len(items)} items"
          + (f", {unavailable} COG(s) not in the bucket" if unavailable else ""), flush=True)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--only", help="comma-separated collection ids to (re)build")
    parser.add_argument("--force", action="store_true", help="rebuild every overview")
    args = parser.parse_args()
    only = set(args.only.split(",")) if args.only else None
    dirs = sorted(p.parent for p in CATALOG.glob("**/collection.json"))
    errors = 0
    for d in dirs:
        if only is not None and d.name not in only:
            continue
        if only is None and not args.force and (d / NAME).exists():
            continue
        try:
            build(d)
        except Exception as exc:  # noqa: BLE001 - report, carry on with the next event
            errors += 1
            print(f"error {d.relative_to(CATALOG)}: {exc}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
