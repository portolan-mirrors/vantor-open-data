# AGENTS.md: Tibet Earthquake Oct 2026, Vantor Open Data

6 items from 6 acquisitions, 2026-10-07 to 2026-11-05, upstream event `Tibet-Earthquake-Oct-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/tibet-earthquake-oct-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(92.063923, 31.44266))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://vantor-opendata.s3.amazonaws.com/events/Tibet-Earthquake-Oct-2026/B110001101732410.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
