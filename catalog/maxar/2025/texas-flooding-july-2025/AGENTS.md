# AGENTS.md: Texas Flooding July 2025, Maxar Open Data

124 items from 4 acquisitions, 2025-07-08 to 2025-07-09, upstream event `Texas-Flooding-July-2025`. COG CRS: `EPSG:32614`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/texas-flooding-july-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-99.436684, 29.987679))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Texas-Flooding-July-2025/ard/14/031313312111/2025-07-09/1050010043672D00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
