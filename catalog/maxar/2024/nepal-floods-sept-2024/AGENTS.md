# AGENTS.md: Nepal Flooding 2024, Maxar Open Data

533 items from 17 acquisitions, 2022-03-26 to 2024-10-06, upstream event `Nepal-Floods-Sept-2024`. COG CRS: `EPSG:32644`, `EPSG:32645`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/nepal-floods-sept-2024/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(85.387734, 27.765132))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Nepal-Floods-Sept-2024/ard/45/031331122002/2024-10-06/105001003E1F0600-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Check the asset key before you request it: `ms_analytic` is missing from some items.
- Acquisitions span 2022 to 2024: filter on `datetime` to separate pre-event from post-event imagery.
