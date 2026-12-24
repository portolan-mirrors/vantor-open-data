# AGENTS.md: Mount Semeru Eruption 2021, Maxar Open Data

284 items from 7 acquisitions, 2019-05-18 to 2021-12-11, upstream event `volcano-indonesia21`. COG CRS: `EPSG:32749`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2021/volcano-indonesia21/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(113.331647, -8.067552))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/volcano-indonesia21/ard/49/300020330031/2021-12-11/10300100CA894800-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Acquisitions span 2019 to 2021: filter on `datetime` to separate pre-event from post-event imagery.
