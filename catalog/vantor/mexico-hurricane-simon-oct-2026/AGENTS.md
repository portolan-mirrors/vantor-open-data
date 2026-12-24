# AGENTS.md: Mexico Hurricane Simon Oct 2026, Vantor Open Data

31 items from 31 acquisitions, 2026-10-10 to 2026-10-24, upstream event `Mexico-Hurricane-Simon-Oct-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/mexico-hurricane-simon-oct-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-105.237907, 20.660001))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://vantor-opendata.s3.amazonaws.com/events/Mexico-Hurricane-Simon-Oct-2026/B13000110155FD10.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
