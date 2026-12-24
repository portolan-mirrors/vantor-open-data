# AGENTS.md: Floods Spain Oct24 2024, Maxar Open Data

136 items from 12 acquisitions, 2024-03-14 to 2024-11-10, upstream event `Floods-Spain-Oct24`. COG CRS: `EPSG:32630`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/floods-spain-oct24/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-0.36231, 39.427155))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Floods-Spain-Oct24/ard/30/120020121321/2024-11-10/1030010108767300-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
