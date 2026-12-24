# AGENTS.md: Bay of Bengal Cyclone Mocha 2023, Maxar Open Data

206 items from 5 acquisitions, 2023-01-03 to 2023-05-22, upstream event `BayofBengal-Cyclone-Mocha-May-23`. COG CRS: `EPSG:32646`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2023/bayofbengal-cyclone-mocha-may-23/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(92.873912, 20.596523))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/BayofBengal-Cyclone-Mocha-May-23/ard/46/033111333101/2023-05-22/10300110E84B5A00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
