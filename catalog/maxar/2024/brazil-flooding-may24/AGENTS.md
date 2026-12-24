# AGENTS.md: Brazil Flooding 2024, Maxar Open Data

824 items from 38 acquisitions, 2018-12-17 to 2024-05-17, upstream event `Brazil-Flooding-May24`. COG CRS: `EPSG:32722`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/brazil-flooding-may24/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-52.743493, -29.693651))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Brazil-Flooding-May24/ard/22/213131031112/2024-05-17/104001009697E900-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Acquisitions span 2018 to 2024: filter on `datetime` to separate pre-event from post-event imagery.
