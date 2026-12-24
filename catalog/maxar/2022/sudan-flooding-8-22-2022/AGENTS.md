# AGENTS.md: Sudan Flooding 2022, Maxar Open Data

57 items from 7 acquisitions, 2022-03-23 to 2022-09-07, upstream event `Sudan-flooding-8-22-2022`. COG CRS: `EPSG:32634`, `EPSG:32637`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/sudan-flooding-8-22-2022/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(23.34223, 10.551925))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Sudan-flooding-8-22-2022/ard/34/122200130231/2022-09-07/105001002E827C00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
