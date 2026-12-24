# AGENTS.md: Hurricane Melissa October 2025, Maxar Open Data

8,469 items from 134 acquisitions, 2022-10-13 to 2025-11-09, upstream event `Hurricane-Melissa-Oct-2025`. COG CRS: `EPSG:32617`, `EPSG:32618`, `EPSG:32619`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/hurricane-melissa-oct-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-76.481204, 21.001095))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Hurricane-Melissa-Oct-2025/ard/18/033111302223/2025-11-09/10400100B1A8E900-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
- Acquisitions span 2022 to 2025: filter on `datetime` to separate pre-event from post-event imagery.
