# AGENTS.md: Cyclone Senyar Indonesia November 2025, Maxar Open Data

44 items from 1 acquisitions, 2025-11-30 to 2025-11-30, upstream event `Cyclone-Senyar-Indonesia-Nov-2025`. COG CRS: `EPSG:32647`.
The item model, CRS rules and quirks shared by every Maxar event are in
[the program guide](../../../maxar/AGENTS.md). Licence: CC BY-NC 4.0, non-commercial.

## Scenes over a point

```sql
INSTALL spatial; LOAD spatial;
SELECT id, datetime, platform, assets.visual.href AS cog
FROM read_parquet('https://data.source.coop/portolan-mirrors/vantor-open-data/maxar/2025/cyclone-senyar-indonesia-nov-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(99.112389, 1.786835))
ORDER BY datetime;
```

## Read the newest scene

```python
import rasterio
with rasterio.open("https://maxar-opendata.s3.amazonaws.com/events/Cyclone-Senyar-Indonesia-Nov-2025/ard/47/122222022010/2025-11-30/102001011DCD2700-visual.tif") as src:
    print(src.crs, src.shape, src.overviews(1))
```

## Particular to this event

- None beyond the program's.
