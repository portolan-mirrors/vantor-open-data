# AGENTS.md: Bordeaux France Wildfire July 2026, Vantor Open Data

8 items from 8 acquisitions, 2025-06-28 to 2026-08-02, upstream event `Bordeaux-France-Wildfire-July-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/bordeaux-france-wildfire-july-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-0.909737, 44.884797))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://vantor-opendata.s3.amazonaws.com/events/Bordeaux-France-Wildfire-July-2026/B150002101AF5610.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
