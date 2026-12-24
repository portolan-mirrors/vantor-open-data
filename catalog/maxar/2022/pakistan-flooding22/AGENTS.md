# AGENTS.md: Pakistan Flooding 2022, Maxar Open Data

2,549 items from 63 acquisitions, 2019-11-29 to 2022-10-11, upstream event `pakistan-flooding22`. COG CRS: `EPSG:32642`, `EPSG:32643`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/pakistan-flooding22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(72.51916, 35.558925))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/pakistan-flooding22/ard/43/031133212211/2022-10-11/105001002F4D9C00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
- Acquisitions span 2019 to 2022: filter on `datetime` to separate pre-event from post-event imagery.
