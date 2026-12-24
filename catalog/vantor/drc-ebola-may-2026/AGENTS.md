# AGENTS.md: DRC Ebola May 2026, Vantor Open Data

27 items from 27 acquisitions, 2025-06-25 to 2026-11-04, upstream event `DRC-Ebola-May-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/drc-ebola-may-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(27.703741, 2.48928))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://vantor-opendata.s3.amazonaws.com/events/DRC-Ebola-May-2026/B16000110293EE10.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- The publisher wrote the event date as `2026-04-24:T00.00.00Z`; `odp:event_date` holds it as `2026-04-24T00:00:00Z`.
