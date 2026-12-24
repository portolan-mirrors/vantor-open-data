# AGENTS.md: Kentucky Flooding 2022, Maxar Open Data

185 items from 10 acquisitions, 2021-07-03 to 2022-08-07, upstream event `kentucky-flooding-7-29-2022`. COG CRS: `EPSG:32617`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/kentucky-flooding-7-29-2022/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-83.112437, 37.149435))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/kentucky-flooding-7-29-2022/ard/17/031133013012/2022-08-07/10300100D8629B00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
