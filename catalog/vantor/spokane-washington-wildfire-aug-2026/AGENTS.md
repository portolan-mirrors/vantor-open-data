# AGENTS.md: Spokane Washington Wildfire Aug 2026, Vantor Open Data

9 items from 9 acquisitions, 2026-06-23 to 2026-08-08, upstream event `Spokane-Washington-Wildfire-Aug-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/spokane-washington-wildfire-aug-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-117.140518, 47.697133))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://vantor-opendata.s3.amazonaws.com/events/Spokane-Washington-Wildfire-Aug-2026/B120001100FCD810.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
