# AGENTS.md: Afghanistan Earthquake 2022, Maxar Open Data

395 items from 15 acquisitions, 2021-06-09 to 2022-06-27, upstream event `afghanistan-earthquake22`. COG CRS: `EPSG:32642`, `EPSG:32645`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/afghanistan-earthquake22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(69.72081, 33.156266))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/afghanistan-earthquake22/ard/42/120200201121/2022-06-27/10300100D4928800-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
