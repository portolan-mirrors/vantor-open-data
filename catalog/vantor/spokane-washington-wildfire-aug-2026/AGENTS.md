# AGENTS.md: Spokane Washington Wildfire Aug 2026, Vantor Open Data

Every claim here is quoted from the upstream STAC or measured from it at build time.

## What this is

9 STAC items for the `Spokane-Washington-Wildfire-Aug-2026` event of the Vantor Open Data Program.
The imagery is full-strip Cloud-Optimized GeoTIFFs, one per acquisition. Asset hrefs point at the publisher's
`s3://vantor-opendata` bucket, which serves range requests and CORS, so GDAL,
rasterio and browsers read the COGs in place.

License: CC BY-NC 4.0, non-commercial only. Credit "Imagery © Vantor, CC BY-NC 4.0".

## Query the item index

`items.parquet` holds one row per item: `id`, `datetime`, `geometry` (footprint,
EPSG:4326), `bbox`, the item properties, and `assets` as a struct. DuckDB reads it
over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/spokane-washington-wildfire-aug-2026/items.parquet')
ORDER BY datetime DESC
LIMIT 5;
```

To find scenes that cover a point, filter on the footprint:

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/spokane-washington-wildfire-aug-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-117.3176, 47.7427));
```

## Read a COG

```python
import rasterio
with rasterio.open("https://vantor-opendata.s3.amazonaws.com/events/Spokane-Washington-Wildfire-Aug-2026/B040001100002410.tif") as src:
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
