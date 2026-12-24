# AGENTS.md: Turkey and Syria Earthquake 2023, Maxar Open Data

Every claim here is quoted from the upstream STAC or measured from it at build time.

## What this is

2,115 STAC items for the `Kahramanmaras-turkey-earthquake-23` event of the Maxar Open Data Program.
The imagery is Maxar ARD tiles: Cloud-Optimized GeoTIFFs cut to a quadkey grid, one item per tile and acquisition. Asset hrefs point at the publisher's
`s3://maxar-opendata` bucket, which serves range requests and CORS, so GDAL,
rasterio and browsers read the COGs in place.

License: CC BY-NC 4.0, non-commercial only. Credit "Imagery © Maxar Intelligence (now Vantor), CC BY-NC 4.0".

## Query the item index

`items.parquet` holds one row per item: `id`, `datetime`, `geometry` (footprint,
EPSG:4326), `bbox`, the item properties, and `assets` as a struct. DuckDB reads it
over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/kahramanmaras-turkey-earthquake-23/items.parquet')
ORDER BY datetime DESC
LIMIT 5;
```

To find scenes that cover a point, filter on the footprint:

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/kahramanmaras-turkey-earthquake-23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(37.8065, 37.1740));
```

## Read a COG

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Kahramanmaras-turkey-earthquake-23/ard/37/120020230322/2021-02-28/1040010067C49900-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Quirks

- The collection id is a lowercase form of the upstream event id. The upstream id is
  kept verbatim in `odp:event_id` on the collection.
- `datetime` was normalised to RFC 3339. Upstream Maxar items write it as
  `2021-05-07 19:02:56Z`.
- Item ids are `<catalog_id>-z<utm_zone>-<quadkey>`. Upstream ids are
  `<utm_zone>/<quadkey>/<catalog_id>`. Group by `catalog_id` to get one acquisition.
- Tiles are in the UTM zone in `proj:code` (for example `EPSG:32617`), not
  EPSG:4326. Footprints in `geometry` are EPSG:4326.
- The ARD masks carry the `metadata` role. The vector masks (`data-mask`,
  `cloud-mask` and others) are GeoPackage, not cloud-native. The `*-raster`
  masks are COGs.
- Upstream items have no pre/post `phase` label. Compare `datetime` with the event
  date yourself.
