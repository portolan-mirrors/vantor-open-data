# AGENTS.md: Venezuela Earthquake Jun 2026, Vantor Open Data

48 items from 48 acquisitions, 2025-11-03 to 2026-06-30, upstream event `Venezuela-Earthquake-Jun-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/venezuela-earthquake-jun-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-68.19615, 10.480543))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://vantor-opendata.s3.amazonaws.com/events/Venezuela-Earthquake-Jun-2026/B1500011018A1110.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
