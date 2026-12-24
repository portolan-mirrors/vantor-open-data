# AGENTS.md: Marianas Typhoon Bavi Jul 2026, Vantor Open Data

6 items from 6 acquisitions, 2026-04-25 to 2026-07-03, upstream event `Marianas-Typhoon-Bavi-Jul-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/marianas-typhoon-bavi-jul-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(145.618891, 14.985714))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://vantor-opendata.s3.amazonaws.com/events/Marianas-Typhoon-Bavi-Jul-2026/B04000110015C010.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- The publisher wrote the event date as `2026-07-06:00:00:00Z`; `odp:event_date` holds it as `2026-07-06T00:00:00Z`.
