# AGENTS.md: Marshall Fire 2021, Maxar Open Data

Every claim here is quoted from the upstream STAC or measured from it at build time.

## What this is

15 STAC items for the `Marshall-Fire-21-Update` event of the Maxar Open Data Program.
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
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2021/marshall-fire-21-update/items.parquet')
ORDER BY datetime DESC
LIMIT 5;
```

To find scenes that cover a point, filter on the footprint:

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2021/marshall-fire-21-update/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-105.2002, 39.9658));
```

## Read a COG

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Marshall-Fire-21-Update/ard/13/031131113120/2021-12-30/10200100BCB1A500-visual.tif") as src:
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
