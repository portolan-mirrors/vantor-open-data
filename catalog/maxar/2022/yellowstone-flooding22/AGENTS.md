# AGENTS.md: Yellowstone Flooding 2022, Maxar Open Data

280 items from 5 acquisitions, 2022-06-15 to 2022-06-18, upstream event `yellowstone-flooding22`. COG CRS: `EPSG:32612`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/yellowstone-flooding22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-110.531954, 45.720186))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/yellowstone-flooding22/ard/12/120000002133/2022-06-18/10300100D51B8C00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
