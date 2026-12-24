# AGENTS.md: Spain Portugal Flooding Feb 2026, Vantor Open Data

Every claim here is quoted from the upstream STAC or measured from it at build time.

## What this is

One scene for the `Spain-Portugal-Flooding-Feb-2026` event of the Vantor Open Data Program.
The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition. Asset hrefs point at the publisher's
`s3://vantor-opendata` bucket, which serves range requests and CORS, so GDAL,
rasterio and browsers read the COGs in place.

License: CC BY-NC 4.0, non-commercial only. Credit "Imagery © Vantor, CC BY-NC 4.0".

## One scene

This event has one scene, so the collection carries its COG as a collection-level
asset and has no items or `items.parquet`.

## Read a COG

```python
import rasterio
with rasterio.open("https://vantor-opendata.s3.amazonaws.com/events/Spain-Portugal-Flooding-Feb-2026/103001012263FC00.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Quirks

- The collection id is a lowercase form of the upstream event id. The upstream id is
  kept verbatim in `odp:event_id` on the collection.
- `datetime` was normalised to RFC 3339. Upstream Maxar items write it as
  `2021-05-07 19:02:56Z`.
- Each item is one full acquisition strip. The visual COG can be tens of GB; read
  it through its overviews or a window, never whole.
- `phase` (`pre` or `post`) is the publisher's label. `published` is when the
  publisher released the scene.
