# AGENTS.md: Ghana Explosion 2022, Maxar Open Data

223 items from 3 acquisitions, 2020-01-06 to 2022-01-22, upstream event `ghana-explosion22`. COG CRS: `EPSG:32630`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2022/ghana-explosion22/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-1.952961, 5.58963))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/ghana-explosion22/ard/30/122220010311/2022-01-22/105001002974C700-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Acquisitions span 2020 to 2022: filter on `datetime` to separate pre-event from post-event imagery.
