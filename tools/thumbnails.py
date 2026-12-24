#!/usr/bin/env python3
"""Write a 3:2 thumbnail.jpg for every collection from one of its own scenes.

The imagery is a display-ready RGB COG, so the thumbnail is the imagery
itself, read through the COG overviews over HTTPS. No full-resolution pixels
are downloaded.

Scene choice, per collection:
- Vantor events: the latest `post`-event scene, else the latest scene.
- Maxar events: among the latest acquisition's tiles, the one with the most
  valid data (`tile:data_area`) and the least cloud (`tile:clouds_percent`).

Each crop is a 3:2 window of the scene (three along a long strip). Crops
that are mostly nodata or uniform are dropped. Of the first eight usable
candidate scenes, the crop with the most ground texture and least cloud wins. Run tools/build_catalog.py again afterwards so collection.json picks
up the thumbnail asset with its size and checksum.

Usage:
    ~/.local/share/uv/tools/portolan-cli/bin/python tools/thumbnails.py [--force] [--workers 8]
"""
from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import rasterio
from PIL import Image
from rasterio.windows import Window

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog"
WIDTH, HEIGHT = 600, 400

GDAL_ENV = {
    "GDAL_DISABLE_READDIR_ON_OPEN": "EMPTY_DIR",
    "AWS_NO_SIGN_REQUEST": "YES",
    "GDAL_HTTP_MULTIRANGE": "YES",
    "GDAL_HTTP_MERGE_CONSECUTIVE_RANGES": "YES",
    "CPL_VSIL_CURL_ALLOWED_EXTENSIONS": ".tif",
}


def walk_items(path: Path, doc: dict):
    """Every item below a collection, through any browsing catalogs."""
    for link in doc["links"]:
        target = path.parent / link["href"]
        if link["rel"] == "item":
            yield json.loads(target.read_text())
        elif link["rel"] == "child":
            yield from walk_items(target, json.loads(target.read_text()))


def candidates(coll_dir: Path) -> list[str]:
    """Visual COG hrefs to try, best first."""
    coll = json.loads((coll_dir / "collection.json").read_text())
    items = list(walk_items(coll_dir / "collection.json", coll))
    if not items:  # single-scene collection: the COG is a collection asset
        return [a["href"] for a in coll["assets"].values() if a["type"].startswith("image/tiff")]

    def acquisition(it: dict) -> str:
        # Maxar ARD tiles share a catalog_id per acquisition; a Vantor item is
        # one whole acquisition and has no catalog_id.
        return it["properties"].get("catalog_id") or it["id"]

    def score(it: dict) -> tuple:
        p = it["properties"]
        bands = it["assets"].get("visual", {}).get("eo:bands") or []
        return (
            p.get("phase") == "post",
            len(bands) != 1,  # WorldView-1 visual tiles are panchromatic
            acquisition(it) == latest_acq,
            p.get("tile:data_area", 0) * (1 - p.get("tile:clouds_percent", 0) / 100),
            -(p.get("eo:cloud_cover") or 0),
            p["datetime"],
        )

    latest_acq = acquisition(max(items, key=lambda it: it["properties"]["datetime"]))
    items.sort(key=score, reverse=True)
    return [it["assets"]["visual"]["href"] for it in items[:25] if "visual" in it["assets"]]


def score_crop(rgb: np.ndarray, valid: np.ndarray) -> float:
    """Higher for crops with ground detail, lower for sea, cloud and haze.

    Texture is the mean absolute difference between neighbouring pixels of
    the grey image. Cloud is the share of near-white pixels.
    """
    grey = rgb.mean(axis=2)
    texture = (np.abs(np.diff(grey, axis=0)).mean() + np.abs(np.diff(grey, axis=1)).mean()) / 2
    # Cloud is bright and grey: every band high and the bands close together.
    bright = rgb.min(axis=2) > np.percentile(grey[valid], 50) + 40
    grey_px = (rgb.max(axis=2) - rgb.min(axis=2)) < 25
    cloud = (bright & grey_px)[valid].mean()
    return float(texture * max(0.0, 1 - 3 * cloud))


def render(href: str) -> list[tuple[float, Image.Image]]:
    """Scored 3:2 crops of one scene. Long strips give three crops."""
    crops = []
    with rasterio.Env(**GDAL_ENV), rasterio.open(href) as src:
        h, w = src.height, src.width
        if w * 2 / 3 <= h:
            win_w, win_h = w, int(w * 2 / 3)
        else:
            win_w, win_h = int(h * 3 / 2), h
        if h > 3 * win_h:
            centres = [0.3, 0.5, 0.7]
        else:
            centres = [0.5]
        indexes = [1, 2, 3] if src.count >= 3 else [1, 1, 1]
        for c in centres:
            top = int(min(max(h * c - win_h / 2, 0), h - win_h))
            win = Window((w - win_w) // 2, top, win_w, win_h)
            bands = src.read(indexes, window=win, out_shape=(3, HEIGHT, WIDTH))
            mask = src.dataset_mask(window=win, out_shape=(HEIGHT, WIDTH))
            valid = mask > 0
            if valid.mean() < 0.8:
                continue
            rgb = np.moveaxis(bands, 0, -1).astype(np.float32)
            if rgb[valid].std() < 6:
                continue
            score = score_crop(rgb, valid)
            # One 1-99 percentile stretch over all bands and valid pixels, so
            # dim scenes read and the colour balance is kept.
            lo, hi = np.percentile(rgb[valid], [1, 99])
            out = np.clip((rgb - lo) / max(hi - lo, 1) * 255, 0, 255).astype(np.uint8)
            out[~valid] = 255
            crops.append((score, Image.fromarray(out, "RGB")))
    return crops


def thumbnail(coll_dir: Path, force: bool) -> str:
    out = coll_dir / "thumbnail.jpg"
    if out.exists() and not force:
        return f"skip   {coll_dir.name}"
    best: tuple[float, Image.Image, str] | None = None
    tried = 0
    for href in candidates(coll_dir):
        try:
            crops = render(href)
        except (rasterio.errors.RasterioIOError, ValueError, IndexError) as exc:
            print(f"warn   {coll_dir.name}: {href}: {exc}", file=sys.stderr)
            continue
        if not crops:
            continue  # all nodata or uniform: not a usable candidate
        for score, img in crops:
            if best is None or score > best[0]:
                best = (score, img, href)
        tried += 1
        if tried >= 8 and best is not None:
            break
    if best is None:
        return f"FAIL   {coll_dir.name}: no candidate scene gave a usable crop"
    best[1].save(out, "JPEG", quality=85, optimize=True)
    return f"ok     {coll_dir.name} <- {best[2]} (score {best[0]:.1f})"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--only", help="comma-separated collection ids")
    args = parser.parse_args()
    dirs = sorted(p.parent for p in CATALOG.glob("**/collection.json"))
    if args.only:
        wanted = set(args.only.split(","))
        dirs = [d for d in dirs if d.name in wanted]
    with ThreadPoolExecutor(args.workers) as pool:
        results = list(pool.map(lambda d: thumbnail(d, args.force), dirs))
    for line in results:
        print(line)
    return 1 if any(line.startswith("FAIL") for line in results) else 0


if __name__ == "__main__":
    sys.exit(main())
