# AGENTS.md: Spain Portugal Flooding Feb 2026, Vantor Open Data

One scene, 2026-02-15 to 2026-02-15, upstream event `Spain-Portugal-Flooding-Feb-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

One scene, carried as a collection asset: there is no `items.parquet`.

## Read the newest scene

```python
import rasterio
with rasterio.open("https://vantor-opendata.s3.amazonaws.com/events/Spain-Portugal-Flooding-Feb-2026/103001012263FC00.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
