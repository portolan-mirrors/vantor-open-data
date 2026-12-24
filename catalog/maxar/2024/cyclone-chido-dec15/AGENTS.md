# AGENTS.md: Cyclone Chido 2024, Maxar Open Data

118 items from 29 acquisitions, 2024-05-23 to 2025-01-01, upstream event `Cyclone-Chido-Dec15`. COG CRS: `EPSG:32737`, `EPSG:32738`, `EPSG:32739`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/cyclone-chido-dec15/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(45.293937, -12.845429))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Cyclone-Chido-Dec15/ard/38/300200022310/2025-01-01/104001009F6F0800-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `cloud-mask`, `cloud-mask-raster`, `cloud-shadow-mask` is missing from some items.
