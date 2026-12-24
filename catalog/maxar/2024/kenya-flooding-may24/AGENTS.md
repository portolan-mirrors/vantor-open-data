# AGENTS.md: Kenya Flooding 2024, Maxar Open Data

55 items from 2 acquisitions, 2023-11-30 to 2024-05-11, upstream event `Kenya-Flooding-May24`. COG CRS: `EPSG:32737`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/kenya-flooding-may24/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(36.95219, -1.364875))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Kenya-Flooding-May24/ard/37/211111032230/2024-05-11/105001003B003900-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
