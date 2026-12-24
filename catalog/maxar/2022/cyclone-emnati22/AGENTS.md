# AGENTS.md: Cyclone Emnati 2022, Maxar Open Data

794 items from 6 acquisitions, 2020-08-11 to 2022-02-28, upstream event `cyclone-emnati22`. COG CRS: `EPSG:32738`, `EPSG:32739`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/cyclone-emnati22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(47.719608, -24.030915))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/cyclone-emnati22/ard/38/302000130311/2022-02-28/105001002A31C400-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Acquisitions span 2020 to 2022: filter on `datetime` to separate pre-event from post-event imagery.
