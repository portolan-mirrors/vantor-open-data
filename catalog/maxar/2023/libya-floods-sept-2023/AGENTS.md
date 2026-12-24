# AGENTS.md: Libya Floods 2023, Maxar Open Data

186 items from 15 acquisitions, 2023-01-22 to 2023-09-22, upstream event `Libya-Floods-Sept-2023`. COG CRS: `EPSG:32634`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/libya-floods-sept-2023/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(20.894077, 32.445319))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Libya-Floods-Sept-2023/ard/34/031311331130/2023-09-22/10300100ED044500-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
