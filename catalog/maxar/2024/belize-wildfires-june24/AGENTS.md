# AGENTS.md: Belize Wildfires 2024, Maxar Open Data

90 items from 7 acquisitions, 2019-08-29 to 2024-06-03, upstream event `Belize-Wildfires-June24`. COG CRS: `EPSG:32616`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2024/belize-wildfires-june24/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-88.871919, 16.851438))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Belize-Wildfires-June24/ard/16/033131013022/2024-06-03/105001003B701E00-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Acquisitions span 2019 to 2024: filter on `datetime` to separate pre-event from post-event imagery.
