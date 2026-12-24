# AGENTS.md: Nepal Flooding Aug 2026, Vantor Open Data

33 items from 33 acquisitions, 2021-10-16 to 2026-09-18, upstream event `Nepal-Flooding-Aug-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/nepal-flooding-aug-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(85.520348, 28.208601))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://vantor-opendata.s3.amazonaws.com/events/Nepal-Flooding-Aug-2026/B160001101ECBD10.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- Acquisitions span 2021 to 2026: filter on `datetime` to separate pre-event from post-event imagery.
