# AGENTS.md: Colombia Earthquake Aug 2026, Vantor Open Data

23 items from 23 acquisitions, 2026-07-16 to 2026-09-13, upstream event `Colombia-Earthquake-Aug-2026`. The COGs declare no CRS in STAC; read it from the file.
The item model, CRS rules and quirks shared by every Vantor event are in
[the program guide](../../vantor/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/vantor/colombia-earthquake-aug-2026/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-75.916497, 4.425435))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://vantor-opendata.s3.amazonaws.com/events/Colombia-Earthquake-Aug-2026/B030001100FF9510.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
